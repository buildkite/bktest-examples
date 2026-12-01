package kitesize

import "testing"

func TestWingspanIncludesBothWings(t *testing.T) {
	if got := Wingspan(24, 30); got != 54 {
		t.Fatalf("Wingspan(24, 30) = %d, want 54", got)
	}
}

func TestSailWidthSplitsIntoEqualPanels(t *testing.T) {
	got, ok := PanelWidth(60, 3)
	if !ok {
		t.Fatal("PanelWidth(60, 3) reported an invalid panel count")
	}
	if got != 20 {
		t.Fatalf("PanelWidth(60, 3) = %d, want 20", got)
	}
}

func TestSailRequiresAtLeastOnePanel(t *testing.T) {
	if _, ok := PanelWidth(60, 0); ok {
		t.Fatal("PanelWidth(60, 0) accepted a sail with no panels")
	}
}
