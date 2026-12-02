"""
Tests for pricing.py - Booknest's checkout money functions.
Run with:  pytest -v
"""

from pricing import member_price, add_gst, delivery_fee, loyalty_points


# member_price
def test_member_price_normal():
    assert member_price(1000, 10) == 900        # 10% off


def test_member_price_zero_discount():
    assert member_price(1000, 0) == 1000        # edge: 0% off → same price


def test_member_price_full_discount():
    assert member_price(250, 100) == 0          # edge: 100% off → free


# add_gst
def test_add_gst_default_rate():
    assert add_gst(1000) == 1050                # default 5%


def test_add_gst_custom_rate():
    assert add_gst(1000, 18) == 1180            # custom rate


# delivery_fee
def test_delivery_fee_above_threshold():
    assert delivery_fee(600) == 0               # above 500 → free


def test_delivery_fee_below_threshold():
    assert delivery_fee(300) == 40              # below 500 → flat 40


def test_delivery_fee_at_threshold():
    assert delivery_fee(500) == 0               # edge: exactly 500 → still free


# loyalty_points
def test_loyalty_points_normal():
    assert loyalty_points(950) == 9             # 1 point per whole 100


def test_loyalty_points_under_100():
    assert loyalty_points(99) == 0              # edge: under 100 → 0 points