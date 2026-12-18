//go:build windows

package vaz

import "syscall"

const defaultLibName = "veeam_az.dll"

func openLibrary(path string) (uintptr, error) {
	h, err := syscall.LoadLibrary(path)
	return uintptr(h), err
}
