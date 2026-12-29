# Exception chaining shows why a new domain error happened.


class RegistrationError(Exception):
    """Raised when the complete registration process fails."""


def convert_age(age_text):
    try:
        return int(age_text)
    except ValueError as error:
        # Re-raise as a domain exception and preserve the original cause.
        raise RegistrationError("Registration rejected") from error


try:
    print("Age accepted:", convert_age("24"))
    print("Age accepted:", convert_age("unknown"))
except RegistrationError as error:
    print(error)
    print("Original cause:", type(error.__cause__).__name__)

# Expected output:
# Age accepted: 24
# Registration rejected
# Original cause: ValueError
