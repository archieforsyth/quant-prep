# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 12:20:14 2026

@author: User
"""
import math
import numpy as np

def portfolio_return(weights, returns):
    """Weighted return of a portfolio.
    
    weights: fractions that sum to 1, e.g. [0.6, 0.4]
    returns: each asset's return, e.g. [0.05, -0.02]
    """
    
    if len(weights) != len(returns):
        raise ValueError("weights and returns must be the same length")
    if abs(sum(weights)-1) > 1e-9:
        raise ValueError("weights must sum to 1")
    return sum(w*r for w, r in zip(weights, returns))


def max_drawdown(prices):
    """Largest peak-to-trough fall, as a negative fraction (e.g. -0.25 = -25%)."""
    if len(prices) == 0:
        raise ValueError("prices must not be empty")
    peak = prices[0]
    worst = 0.0
    for price in prices:
        # new high, update the peak
        if price > peak:
            peak = price
        # how far below the peak are we now
        drawdown = (price - peak)/peak
        if drawdown < worst:
            worst = drawdown
            # new worst fall
    return worst


def average_drawdown(prices):
    peak = prices[0]
    total = 0.0
    for price in prices:
        peak = max(peak, price)
        total += (price - peak)/peak
    return total/len(prices)


def volatility(prices, periods_per_year):
    """Annualised volatility from a list of prices (daily by default)."""
    if len(prices) < 3:
        raise ValueError("need at least 3 prices")
    log_returns = np.diff(np.log(prices))
    #array of differences of log of prices, i.e. daily return
    return np.std(log_returns, ddof=1) * np.sqrt(periods_per_year)
    #ddof=1 ensures division by n-1, not n
