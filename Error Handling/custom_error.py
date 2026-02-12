class RuntimeErrorWithCode(Exception):
    """
    Exception raise when a specific error code is needed
    """
    def __init__(self, message, code):
        super().__init__(f'Error code {code}: {message}')
        self.code = code

err = RuntimeErrorWithCode('An Error happened. ', 500)
print(err.__doc__)