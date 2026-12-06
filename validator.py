class UserInputValidator:
    def __init__(self):
        self.valid_numbers = []
        self.invalid_inputs = []

    def validate_positive_integers(self, inputs):
        self.valid_numbers = []
        self.invalid_inputs = []

        for text in inputs:
            try:
                number = int(text.strip())
            except (ValueError, AttributeError):
                # Not a whole number (e.g. "abc", "3.5", "") or not a string at all
                self.invalid_inputs.append(text)
                continue

            if number > 0:
                self.valid_numbers.append(number)
            else:
                # Zero and negative numbers don't count as positive
                self.invalid_inputs.append(text)

        return self.valid_numbers

    def display_validation_message(self):
        print(f"Validation complete: {len(self.valid_numbers)} valid, "
              f"{len(self.invalid_inputs)} rejected.")

        if self.valid_numbers:
            print(f"Positive integers: {self.valid_numbers}")
        else:
            print("No positive integers were found.")

        if self.invalid_inputs:
            print(f"Rejected inputs: {self.invalid_inputs}")
