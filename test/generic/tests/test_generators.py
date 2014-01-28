# -*- coding:utf-8 -*-
from re import compile
from string import (ascii_letters, ascii_lowercase, ascii_uppercase, digits, hexdigits, octdigits, punctuation,
                    whitespace)
from datetime import date, datetime

from django import VERSION
from django.test import TestCase

from mock import patch
from model_mommy import generators
from model_mommy import timezone


if VERSION < (1, 4):
    from test.generic.forms import DummyIPAddressFieldForm

    class MommyGeneratesIPAddresses(TestCase):
        def test_create_model_with_valid_ipv4(self):
            form_data = {
                'ip': generators.gen_ipv4(),
            }
            self.assertTrue(DummyIPAddressFieldForm(form_data).is_valid())
else:
    from test.generic.forms import DummyGenericIPAddressFieldForm

    class MommyGeneratesIPAddresses(TestCase):
        def test_create_model_with_valid_ipv4(self):
            form_data = {
                'ip': generators.gen_ipv4(),
            }
            self.assertTrue(DummyGenericIPAddressFieldForm(form_data).is_valid())

        def test_create_model_with_valid_ipv6(self):
            form_data = {
                'ip': generators.gen_ipv6(),
            }
            self.assertTrue(DummyGenericIPAddressFieldForm(form_data).is_valid())


class GeneratesStrings(TestCase):
    def test_generates_strings(self):
        self.assertIn(generators.gen_string(max_length=1, chars=ascii_letters), ascii_letters)
        self.assertIn(generators.gen_string(max_length=1, chars=ascii_lowercase), ascii_lowercase)
        self.assertIn(generators.gen_string(max_length=1, chars=ascii_uppercase), ascii_uppercase)
        self.assertIn(generators.gen_string(max_length=1, chars=digits), digits)
        self.assertIn(generators.gen_string(max_length=1, chars=hexdigits), hexdigits)
        self.assertIn(generators.gen_string(max_length=1, chars=octdigits), octdigits)
        self.assertIn(generators.gen_string(max_length=1, chars=punctuation), punctuation)
        self.assertIn(generators.gen_string(max_length=1, chars=whitespace), whitespace)
        try:
            # Python 3 does NOT defined these string constants
            from string import letters, lowercase, uppercase

            self.assertIn(generators.gen_string(max_length=1, chars=letters), letters)
            self.assertIn(generators.gen_string(max_length=1, chars=lowercase), lowercase)
            self.assertIn(generators.gen_string(max_length=1, chars=uppercase), uppercase)
        except ImportError:
            pass

    def test_generates_string_with_prefix_and_suffix(self):
        prefix = generators.gen_string(max_length=5)
        suffix = generators.gen_string(max_length=5)

        regex = compile('%s\w{50}' % prefix)
        self.assertRegexpMatches(generators.gen_string(max_length=50, prefix=prefix), regex)
        regex = compile('\w{50}%s' % suffix)
        self.assertRegexpMatches(generators.gen_string(max_length=50, suffix=suffix), regex)
        regex = compile('%s\w{50}%s' % (prefix, suffix))
        self.assertRegexpMatches(generators.gen_string(max_length=50, prefix=prefix, suffix=suffix), regex)


class GeneratesFloats(TestCase):
    def test_generates_float_instance(self):
        dummy_float = generators.gen_float()
        self.assertTrue(isinstance(dummy_float, float))

    def test_generates_float_range(self):
        min_float = 0.0
        max_float = 1.0
        dummy = generators.gen_float(min_float=min_float, max_float=max_float)
        self.assertGreaterEqual(dummy, min_float)
        self.assertLessEqual(dummy, max_float)


class GeneratesDecimals(TestCase):
    def test_generates_decimal(self):
        dummy_decimal = generators.gen_decimal(max_digits=10, decimal_places=5)
        self.assertEqual(len(str(dummy_decimal).replace('.', '')), 10)

    def test_generates_invalid_decimal(self):
        with self.assertRaises(ValueError):
            generators.gen_decimal(max_digits=0, decimal_places=5)

    def test_generates_invalid_decimal_2(self):
        with self.assertRaises(ValueError):
            generators.gen_decimal(max_digits=0, decimal_places=0)


class GeneratesDates(TestCase):
    def test_generates_date_between_range(self):
        start_date = date(2014, 1, 26)
        end_date = date(2015, 1, 26)
        dummy_date = generators.gen_date(start_date=start_date, end_date=end_date)
        self.assertLessEqual(dummy_date, end_date)
        self.assertGreaterEqual(dummy_date, start_date)

    def test_generates_date_with_end_date(self):
        mock_date = date(2014, 1, 26)
        with patch.object(timezone, 'now', return_value=mock_date):
            end_date = date(2015, 1, 26)
            dummy_date = generators.gen_date(end_date=end_date)
            self.assertLessEqual(dummy_date, end_date)
            self.assertGreaterEqual(dummy_date, mock_date)

    def test_generates_date_with_start_date(self):
        mock_date = date(2015, 1, 26)
        with patch.object(timezone, 'now', return_value=mock_date):
            start_date = date(2014, 1, 26)
            dummy_date = generators.gen_date(start_date=start_date)
            self.assertLessEqual(dummy_date, mock_date)
            self.assertGreaterEqual(dummy_date, start_date)

    def test_generates_date_invalid_range(self):
        with self.assertRaises(ValueError):
            generators.gen_date(start_date=date(2014, 1, 31), end_date=date(2014, 1, 26))


class GeneratesDateTimes(TestCase):
    def test_generates_datetime_between_range(self):
        start_date = datetime(2014, 1, 27, 0, 0, 0, 0)
        end_date = datetime(2014, 1, 27, 23, 59, 59, 99999)
        dummy_datetime = generators.gen_datetime(start_date=start_date, end_date=end_date)
        self.assertLessEqual(dummy_datetime, end_date)
        self.assertGreaterEqual(dummy_datetime, start_date)

    def test_generates_datetime_with_end_date(self):
        mock_datetime = datetime(2014, 1, 27, 0, 0, 0, 22)
        with patch.object(timezone, 'now', return_value=mock_datetime):
            end_date = datetime(2014, 1, 27, 23, 59, 59, 99)
            dummy_datetime = generators.gen_datetime(end_date=end_date)
            self.assertLessEqual(dummy_datetime, end_date)
            self.assertGreaterEqual(dummy_datetime, mock_datetime)

    def test_generates_datetime_with_start_date(self):
        mock_datetime = datetime(2014, 1, 27, 23, 59, 59, 99999)
        with patch.object(timezone, 'now', return_value=mock_datetime):
            start_date = datetime(2014, 1, 27, 0, 0, 0, 0)
            dummy_datetime = generators.gen_datetime(start_date=start_date)
            self.assertLessEqual(dummy_datetime, mock_datetime)
            self.assertGreaterEqual(dummy_datetime, start_date)

    def test_generates_date_invalid_range(self):
        with self.assertRaises(ValueError):
            generators.gen_datetime(start_date=datetime(2014, 1, 27, 23, 59, 59, 99999),
                                    end_date=datetime(2014, 1, 27, 0, 0, 0, 0))
