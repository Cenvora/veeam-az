//go:build darwin || linux || freebsd

package vaz

import (
	"runtime"

	"github.com/ebitengine/purego"
)

var defaultLibName = map[bool]string{true: "libveeam_az.dylib", false: "libveeam_az.so"}[runtime.GOOS == "darwin"]

func openLibrary(path string) (uintptr, error) {
	return purego.Dlopen(path, purego.RTLD_NOW|purego.RTLD_GLOBAL)
}
