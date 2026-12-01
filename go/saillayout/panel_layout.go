package saillayout

import "strings"

func NormalizePanelLayout(layout string) string {
	return strings.ToUpper(strings.TrimSpace(layout))
}

func PanelsMirror(layout string) bool {
	panels := []rune(NormalizePanelLayout(layout))

	for i, j := 0, len(panels)-1; i < j; i, j = i+1, j-1 {
		if panels[i] != panels[j] {
			return false
		}
	}

	return true
}
