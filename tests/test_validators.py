"""Comprehensive tests for validators module."""

from src.utils.validators import (
    is_strong_password,
    is_valid_email,
    is_valid_ip,
    is_valid_phone,
    is_valid_url,
    sanitize_string,
    validate_range,
)


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@example.co.uk") is True

    def test_missing_at(self):
        assert is_valid_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_valid_email("user@") is False

    def test_empty_string(self):
        assert is_valid_email("") is False

    def test_spaces(self):
        assert is_valid_email("user @example.com") is False


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com/path") is True

    def test_missing_scheme(self):
        assert is_valid_url("example.com") is False

    def test_ftp_scheme(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty_string(self):
        assert is_valid_url("") is False


class TestIsValidPhone:
    def test_ten_digits(self):
        assert is_valid_phone("1234567890") is True

    def test_with_country_code(self):
        assert is_valid_phone("+11234567890") is True

    def test_formatted(self):
        assert is_valid_phone("(123) 456-7890") is True

    def test_too_short(self):
        assert is_valid_phone("12345") is False

    def test_too_long(self):
        assert is_valid_phone("123456789012345") is False

    def test_with_dashes(self):
        assert is_valid_phone("123-456-7890") is True


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("MyP@ss1234") is True

    def test_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("myp@ss1234") is False

    def test_no_lowercase(self):
        assert is_strong_password("MYP@SS1234") is False

    def test_no_digit(self):
        assert is_strong_password("MyP@ssword") is False

    def test_no_special_char(self):
        assert is_strong_password("MyPassword1") is False

    def test_all_requirements_met(self):
        assert is_strong_password("C0mplex!ty") is True


class TestIsValidIp:
    def test_valid_ip(self):
        assert is_valid_ip("192.168.1.1") is True

    def test_localhost(self):
        assert is_valid_ip("127.0.0.1") is True

    def test_all_zeros(self):
        assert is_valid_ip("0.0.0.0") is True

    def test_max_values(self):
        assert is_valid_ip("255.255.255.255") is True

    def test_out_of_range(self):
        assert is_valid_ip("256.1.1.1") is False

    def test_negative(self):
        assert is_valid_ip("-1.0.0.0") is False

    def test_too_few_octets(self):
        assert is_valid_ip("192.168.1") is False

    def test_too_many_octets(self):
        assert is_valid_ip("192.168.1.1.1") is False

    def test_non_numeric(self):
        assert is_valid_ip("abc.def.ghi.jkl") is False

    def test_leading_zeros(self):
        assert is_valid_ip("01.01.01.01") is False


class TestSanitizeString:
    def test_escapes_angle_brackets(self):
        assert sanitize_string("<script>") == "&lt;script&gt;"

    def test_escapes_ampersand(self):
        assert sanitize_string("a&b") == "a&amp;b"

    def test_escapes_quotes(self):
        assert sanitize_string('say "hello"') == "say &quot;hello&quot;"

    def test_escapes_single_quotes(self):
        assert sanitize_string("it's") == "it&#x27;s"

    def test_preserves_slash(self):
        assert sanitize_string("path/to") == "path/to"

    def test_clean_string_unchanged(self):
        assert sanitize_string("hello world") == "hello world"

    def test_empty_string(self):
        assert sanitize_string("") == ""

    def test_escapes_all_dangerous_chars(self):
        assert sanitize_string('<a href="x">&') == "&lt;a href=&quot;x&quot;&gt;&amp;"


class TestValidateRange:
    def test_within_range(self):
        assert validate_range(5, 0, 10) is True

    def test_below_min(self):
        assert validate_range(-1, 0, 10) is False

    def test_above_max(self):
        assert validate_range(11, 0, 10) is False

    def test_no_min(self):
        assert validate_range(-100, max_val=10) is True

    def test_no_max(self):
        assert validate_range(1000, min_val=0) is True

    def test_at_boundaries(self):
        assert validate_range(0, 0, 10) is True
        assert validate_range(10, 0, 10) is True

    def test_no_bounds(self):
        assert validate_range(999) is True
