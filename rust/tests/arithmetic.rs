use rust_example::add;

#[test]
fn adds_two_positive_integers() {
    assert_eq!(add(7, 5), 12);
}

#[test]
fn adding_zero_preserves_the_offset() {
    assert_eq!(add(-9, 0), -9);
}

#[test]
#[ignore = "Example of an ignored test"]
fn adds_at_the_signed_integer_limit() {
    assert_eq!(add(i32::MAX - 1, 1), i32::MAX);
}
