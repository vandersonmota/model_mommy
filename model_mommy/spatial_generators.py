# -*- coding:utf-8 -*-
"""
Generators are callables that return a value used to populate a field.

In this module we have all the spatial generators. For now, only
point generator is implemented.

The default SRID being generated is 4326, corresponding to WGS84.

The LineString and Polygon generators are harder do implement solely based on randomness.
We might need to use regular polygon/linestring approach for them.
"""
from random import randint, choice, random
from django.contrib.gis.geos import Point
from model_mommy.generators import gen_integer

def gen_point(min_x=-90, min_y=-180, max_x=90, max_x=180,min_z=0, max_z=0, srid=4326, with_z=False):

	"""Generates a random point with x, y, optional z and a SRID. Only coordinates are random, SRID is fixed by user."""

    x = random() * gen_integer(min_x, max_x)
    y = random() * gen_integer(min_y, max_y)
    if with_z:
    	z = random() * gen_integer(min_z, max_z)

    if with_z:
    	return Point(x=x, y=y, z=z, srid=srid)
    else:
    	return Point(x=x, y=y, srid=srid)