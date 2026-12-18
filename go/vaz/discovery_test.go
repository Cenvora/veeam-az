package vaz_test

import (
	"context"
	"errors"
	"net/http"
	"net/http/httptest"
	"net/url"
	"strconv"
	"testing"
	"time"

	"github.com/Cenvora/veeam-az/go/vaz"
)

func TestDetectAPIVersion(t *testing.T) {
	m := newMock(t)
	ctx := context.Background()
	v, err := vaz.DetectAPIVersion(ctx, m.URL, vaz.ProbeOptions{})
	if err != nil || v != "v8" {
		t.Fatalf("got %q, %v", v, err)
	}
	v, err = vaz.DetectAPIVersion(ctx, "http://127.0.0.1:9", vaz.ProbeOptions{Timeout: 2 * time.Second})
	if err != nil || v != "" {
		t.Fatalf("closed port: got %q, %v", v, err)
	}
	var e *vaz.Error
	if _, err := vaz.DetectAPIVersion(ctx, "ftp://vaz", vaz.ProbeOptions{}); !errors.As(err, &e) || e.Kind != "argument" {
		t.Fatalf("ftp: %v", err)
	}
}

func TestDetectRESTAPI(t *testing.T) {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /api/v8/system/about", func(w http.ResponseWriter, r *http.Request) {})
	srv := httptest.NewTLSServer(mux)
	t.Cleanup(srv.Close)
	u, _ := url.Parse(srv.URL)
	port, _ := strconv.Atoi(u.Port())

	ctx := context.Background()
	opts := vaz.ProbeOptions{InsecureSkipVerify: true, Timeout: 2 * time.Second}
	ep, err := vaz.DetectRESTAPI(ctx, u.Hostname(), []int{9, port}, opts)
	if err != nil || ep == nil || ep.Port != port || ep.APIVersion != "v8" {
		t.Fatalf("got %+v, %v", ep, err)
	}
	ep, err = vaz.DetectRESTAPI(ctx, "127.0.0.1", []int{9}, opts)
	if err != nil || ep != nil {
		t.Fatalf("closed port: got %+v, %v", ep, err)
	}
	var e *vaz.Error
	if _, err := vaz.DetectRESTAPI(ctx, "vaz/x", nil, opts); !errors.As(err, &e) || e.Kind != "argument" {
		t.Fatalf("bad host: %v", err)
	}
}

func TestSecond401IsSessionError(t *testing.T) {
	m := newMock(t)
	c := connect(t, m, "v8")
	var e *vaz.Error
	_, err := c.Call(context.Background(), vaz.OpPolicy_GetPolicy, vaz.Params{"policyId": "revoked"}, nil)
	if !errors.As(err, &e) || e.Kind != "session" || e.Status != 401 {
		t.Fatalf("got %v", err)
	}
}
