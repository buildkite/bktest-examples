use rust_example::add;

#[test]
fn adds_two_positive_integers() {
    assert_eq!(add(7, 5), 12);
}

#[test]
fn adds_zero_to_a_negative_number() {
    assert_eq!(add(-9, 0), -9);
}
