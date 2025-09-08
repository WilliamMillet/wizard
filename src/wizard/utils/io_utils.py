class IOUtils:
    @staticmethod
    def get_integer_input(
        prompt: str,
        err_txt: str | None = None,
        *,
        lo: int | float = float('-inf'),
        hi: int | float = float('inf'),
        require_positive=False,
        allowed_set: set[int] | None = None
    ) -> int:
        """
        Repeatedly prompts the user for an input until this input can be parsed
        as an integer. You can also specify an inclusive minimum and maximum.
        """
        while True:
            user_input = input(prompt)
            try:
                int_input = int(user_input)
                if int_input < 0 and require_positive:
                    raise ValueError("Input must be a positive integer")
                if not (lo <= int_input <= hi):
                    raise ValueError(f"Input must be between {lo} and {hi}")
                if allowed_set is not None and int_input not in allowed_set:
                    raise ValueError(f"Input must be in the set {tuple(allowed_set)}")
                return int_input
            except ValueError as err:
                print(err_txt if err_txt else str(err))
