# -*- coding:utf-8 -*-
"""
Generators are callables that return a value used to populate a field.

If this callable has a `required` attribute (a list, mostly), for each item in
the list, if the item is a string, the field attribute with the same name will
be fetched from the field and used as argument for the generator. If it is a
callable (which will receive `field` as first argument), it should return a
list in the format (key, value) where key is the argument name for generator
and value is the value for that argument.
"""
from datetime import date, timedelta
from string import ascii_letters, digits
from decimal import Decimal
from os.path import abspath, join, dirname
from random import randint, choice, uniform

from django import VERSION
from django.core.files.base import ContentFile

from model_mommy import timezone


MAX_LENGTH = 300
# Using sys.maxint here breaks a bunch of tests when running against a
# Postgres database.
MAX_INT = 10000
MAX_FLOAT = 10000.0


def get_content_file(content, name):
    if VERSION < (1, 4):
        return ContentFile(content)
    else:
        return ContentFile(content, name=name)


def gen_file_field():
    name = u'mock_file.txt'
    file_path = abspath(join(dirname(__file__), name))
    with open(file_path, 'rb') as f:
        return get_content_file(f.read(), name=name)


def gen_image_field():
    name = u'mock-img.jpeg'
    file_path = abspath(join(dirname(__file__), name))
    with open(file_path, 'rb') as f:
        return get_content_file(f.read(), name=name)


def gen_from_list(L):
    """Makes sure all values of the field are generated from the list L
    Usage:
    from mommy import Mommy
    class KidMommy(Mommy):
      attr_mapping = {'some_field':gen_from_list([A, B, C])}
    """
    return lambda: choice(list(L))

# -- DEFAULT GENERATORS --


def gen_from_choices(C):
    choice_list = map(lambda x: x[0], C)
    return gen_from_list(choice_list)


def gen_integer(min_int=-MAX_INT, max_int=MAX_INT):
    return randint(min_int, max_int)


def gen_float(min_float=-MAX_FLOAT, max_float=MAX_FLOAT):
    return uniform(min_float, max_float)


def gen_decimal(max_digits, decimal_places):
    """Generates a decimal number.

    If the first digit was a 0, the generated decimal would have `max_digits` - 1 digits and would be inaccurate.
    """
    if decimal_places >= max_digits:
        raise ValueError("max_digits must be greater than decimal_places: %d >= %d." % (decimal_places, max_digits))

    num_as_str = lambda x: ''.join([str(randint(0, 9)) for i in range(x)])
    return Decimal(
        "%s%s.%s" % (str(randint(1, 9)), num_as_str(max_digits - decimal_places - 1), num_as_str(decimal_places)))
gen_decimal.required = ['max_digits', 'decimal_places']


def gen_date(start_date=None, end_date=None):
    if not start_date:
        start_date = timezone.now()
    if not end_date:
        end_date = timezone.now()

    if start_date > end_date:
        raise ValueError("end_date must be equal or later than start_date: %r > %r." % (start_date, end_date))

    return date.fromordinal(randint(start_date.toordinal(), end_date.toordinal()))


def gen_datetime(start_date=None, end_date=None):
    if not start_date:
        start_date = timezone.now()
    if not end_date:
        end_date = timezone.now()

    if start_date > end_date:
        raise ValueError("end_date must be equal or later than start_date: %r > %r." % (start_date, end_date))

    # Gets microseconds between end and start date.
    delta = end_date - start_date
    microseconds = ((delta.days * 86400) + delta.seconds) * 1000000 + delta.microseconds

    offset = randint(0, microseconds)
    return start_date + timedelta(microseconds=offset)


def gen_time():
    return timezone.now().time()


def gen_string(max_length, chars=ascii_letters, prefix='', suffix=''):
    chars = [choice(chars) for i in range(max_length)]
    return prefix + u''.join(chars) + suffix
gen_string.required = ['max_length']


def gen_slug(max_length=50):
    valid_chars = ascii_letters + digits + '_-'
    return u''.join(choice(valid_chars) for i in range(max_length))


def gen_text():
    return gen_string(MAX_LENGTH)


def gen_boolean():
    return choice((True, False))


def gen_url():
    return u'http://www.%s.com' % gen_string(30)


def gen_email():
    return u"%s@example.com" % gen_string(10)


def gen_ipv6():
    return ":".join(format(randint(1, 65535), 'x') for i in range(8))


def gen_ipv4():
    return ".".join(str(randint(1, 255)) for i in range(4))


def gen_content_type():
    from django.contrib.contenttypes.models import ContentType
    from django.db.models import get_models

    return ContentType.objects.get_for_model(choice(get_models()))
