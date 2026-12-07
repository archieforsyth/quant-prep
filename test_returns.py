# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 12:30:21 2026

@author: User
"""

import pytest
from returns import portfolio_return, max_drawdown, volatility

# test portfolio_return

def test_base_case():
    assert portfolio_return([0.6, 0.4], [0.05, -0.02]) == pytest.approx(0.022)

def test_single_asset():
    assert portfolio_return([1.0], [0.07]) == pytest.approx(0.07)

def test_weights_must_sum_to_one():
    with pytest.raises(ValueError):
        portfolio_return([0.5, 0.4], [0.05, 0.02])

def test_length_mismatch():
    with pytest.raises(ValueError):
        portfolio_return([0.6, 0.4], [0.05])

#test max_drawdown

def test_drawdown_simple():
    assert max_drawdown([100, 80, 90]) == pytest.approx(-0.2)

def test_drawdown_peak_later():
    # biggest fall is 100 -> 50, not from the later peak of 200
    assert max_drawdown([100, 50, 200, 180]) == pytest.approx(-0.5)

def test_drawdown_always_rising():
    assert max_drawdown([1, 2, 3]) == 0

def test_drawdown_empty():
    with pytest.raises(ValueError):
        max_drawdown([])

#test volatility

def test_volatility_constant_growth_is_zero():
    # prices growing by exactly 1% a day have identical returns, so zero spread
    prices = [100 * 1.01 ** i for i in range(10)]
    assert volatility(prices, 252) == pytest.approx(0, abs=1e-9)
