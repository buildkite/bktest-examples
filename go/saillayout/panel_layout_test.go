package saillayout

import "testing"

func TestPanelLayoutUsesUppercaseCodesWithoutPadding(t *testing.T) {
	if got := NormalizePanelLayout("  rbr  "); got != "RBR" {
		t.Fatalf("NormalizePanelLayout() = %q, want RBR", got)
	}
}

func TestPanelLayoutMirrorsMatchingWings(t *testing.T) {
	if !PanelsMirror("RBBR") {
		t.Fatal("RBBR should have matching wings")
	}
}

func TestPanelLayoutDetectsMismatchedWings(t *testing.T) {
	if PanelsMirror("RBRB") {
		t.Fatal("RBRB should have mismatched wings")
	}
}
