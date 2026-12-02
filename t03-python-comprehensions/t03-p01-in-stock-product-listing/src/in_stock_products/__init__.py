"""In-Stock Product Listing package initialization.

Exposes the catalog item type definition and the banner extraction utility
for filtering available storefront inventory using list comprehensions.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from in_stock_products.listing import CatalogItem, extract_available_banners

__all__ = ["CatalogItem", "extract_available_banners"]
