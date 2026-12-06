from validator import UserInputValidator

validator_one = UserInputValidator()
validator_two = UserInputValidator()

inputs_one = ["10", "-5", "abc", "0", " 42 ", "3.14", "7"]
inputs_two = ["2", "hello", "-8", "15", "0", "4.5"]

result_one = validator_one.validate_positive_integers(inputs_one)
validator_one.display_validation_message()
print(f"First returned list: {result_one}")

print()

result_two = validator_two.validate_positive_integers(inputs_two)
validator_two.display_validation_message()
print(f"Second returned list: {result_two}")