package vaz_test

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"net/http"
	"net/http/httptest"
	"strconv"
	"testing"
	"time"

	"github.com/Cenvora/veeam-az/go/vaz"
	"github.com/Cenvora/veeam-az/go/vaz/models"
)

func ptr[T any](v T) *T { return &v }

func policyID(i int) string { return fmt.Sprintf("00000000-0000-0000-0000-%012d", i) }

// typedMock serves five backup policies in pages of at most two, as a VBAZ
// appliance does with `results`, plus policy creation and one policy whose JSON
// strays from the spec.
func typedMock(t *testing.T) string {
	t.Helper()
	send := func(w http.ResponseWriter, status int, body string) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(status)
		_, _ = w.Write([]byte(body))
	}
	mux := http.NewServeMux()
	mux.HandleFunc("POST /api/oauth2/token", func(w http.ResponseWriter, r *http.Request) {
		send(w, 200, `{"access_token":"t1","refresh_token":"r1","expires_in":3600}`)
	})
	mux.HandleFunc("GET /api/v8/policies/virtualMachines", func(w http.ResponseWriter, r *http.Request) {
		offset, _ := strconv.Atoi(r.URL.Query().Get("Offset"))
		var items []map[string]any
		for i := offset; i < min(offset+2, 5); i++ { // server caps pages at 2
			items = append(items, map[string]any{"id": policyID(i), "name": "policy " + strconv.Itoa(i), "isBackupConfigured": true})
		}
		out, _ := json.Marshal(map[string]any{"results": items, "offset": offset, "limit": 2, "totalCount": 5})
		send(w, 200, string(out))
	})
	mux.HandleFunc("GET /api/v8/policies/virtualMachines/{id}", func(w http.ResponseWriter, r *http.Request) {
		id := r.PathValue("id")
		if id == policyID(7) {
			send(w, 200, `{"id":"`+id+`","name":42,"snapshotStatus":"FutureStatus","isBackupConfigured":true,"nextExecutionTime":"2026-01-02T03:04:05.123","extra":{"a":1}}`)
			return
		}
		for i := range 5 {
			if id == policyID(i) {
				send(w, 200, `{"id":"`+id+`","name":"policy `+strconv.Itoa(i)+`","snapshotStatus":"Success"}`)
				return
			}
		}
		send(w, 404, `{"title":"Not Found","status":404,"detail":"no such policy"}`)
	})
	mux.HandleFunc("POST /api/v8/policies/virtualMachines", func(w http.ResponseWriter, r *http.Request) {
		var body map[string]any
		_ = json.NewDecoder(r.Body).Decode(&body)
		body["id"] = policyID(9)
		out, _ := json.Marshal(body)
		send(w, 201, string(out))
	})
	srv := httptest.NewServer(mux)
	t.Cleanup(srv.Close)
	return srv.URL
}

func typedConnect(t *testing.T, srv string, onMismatch func(op string, err error)) *vaz.Client {
	t.Helper()
	c, err := vaz.Connect(context.Background(), vaz.Config{
		BaseURL: srv, Username: "svc", Password: "pw", APIVersion: "v8", OnSpecMismatch: onMismatch,
	})
	if err != nil {
		t.Fatal(err)
	}
	return c
}

func TestTypedGet(t *testing.T) {
	c := typedConnect(t, typedMock(t), nil)
	p, err := c.Policy_GetPolicy(context.Background(), policyID(3))
	if err != nil {
		t.Fatal(err)
	}
	if p.ID == nil || *p.ID != policyID(3) || p.Name == nil || *p.Name != "policy 3" ||
		p.SnapshotStatus == nil || *p.SnapshotStatus != models.JobStatusSuccess || p.Priority != nil {
		t.Fatalf("policy %+v", p)
	}
	var apiErr *vaz.Error
	if _, err := c.Policy_GetPolicy(context.Background(), policyID(99)); !errors.As(err, &apiErr) || apiErr.Status != 404 {
		t.Fatalf("want a 404 *vaz.Error, got %v", err)
	}
}

func TestTypedAllAndPage(t *testing.T) {
	c := typedConnect(t, typedMock(t), nil)
	all, err := c.Policy_GetPoliciesAll(context.Background(), &vaz.Policy_GetPoliciesParams{Offset: ptr(int64(3))})
	if err != nil {
		t.Fatal(err)
	}
	if len(all) != 5 || *all[0].ID != policyID(0) || *all[4].ID != policyID(4) {
		t.Fatalf("policies %+v", all)
	}
	page, err := c.Policy_GetPolicies(context.Background(), &vaz.Policy_GetPoliciesParams{Offset: ptr(int64(2))})
	if err != nil {
		t.Fatal(err)
	}
	if len(page.Results) != 2 || *page.Results[0].ID != policyID(2) || page.TotalCount == nil || *page.TotalCount != 5 {
		t.Fatalf("page %+v", page)
	}
}

func TestTypedBody(t *testing.T) {
	c := typedConnect(t, typedMock(t), nil)
	sa := "00000000-0000-0000-0000-0000000000aa"
	p, err := c.Policy_CreatePolicy(context.Background(), &models.NewPolicyFromClient{
		Name: ptr("nightly"), ServiceAccountID: &sa, IsEnabled: ptr(true),
	})
	if err != nil {
		t.Fatal(err)
	}
	if *p.ID != policyID(9) || *p.Name != "nightly" || *p.ServiceAccountID != sa || !*p.IsEnabled {
		t.Fatalf("policy %+v", p)
	}
}

// A server that strays from the spec: a number where a string belongs, an enum
// value the spec does not list, a timestamp without a zone and an unknown field.
// Everything else must still decode.
func TestTypedToleratesSpecDrift(t *testing.T) {
	var mismatches []string
	c := typedConnect(t, typedMock(t), func(op string, err error) { mismatches = append(mismatches, op+": "+err.Error()) })
	p, err := c.Policy_GetPolicy(context.Background(), policyID(7))
	if err != nil {
		t.Fatal(err)
	}
	if *p.ID != policyID(7) || (p.Name != nil && *p.Name != "") || *p.SnapshotStatus != "FutureStatus" || !*p.IsBackupConfigured {
		t.Fatalf("policy %+v", p)
	}
	want := time.Date(2026, 1, 2, 3, 4, 5, 123e6, time.UTC)
	if !p.NextExecutionTime.Equal(want) {
		t.Fatalf("time %v", p.NextExecutionTime)
	}
	if len(mismatches) != 1 {
		t.Fatalf("mismatches %v", mismatches)
	}
}
