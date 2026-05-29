from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "commerce-mcp-server"
)

@mcp.tool()
def get_product_price(product_name: str) -> str:
    """
    Get product price by product name.
    """

    product_prices = {
        "laptop": "$1200",
        "mobile": "$800",
        "monitor": "$500"
    }

    return product_prices.get(
        product_name.lower(),
        "Product not found"
    )

@mcp.tool()
def get_product_stock(product_name: str) -> str:
    """
    Get product stock by product name.
    """

    product_stock = {
        "laptop": "5 available",
        "mobile": "10 available",
        "monitor": "2 available"
    }

    return product_stock.get(
        product_name.lower(),
        "Stock not found"
    )

@mcp.tool()
def get_product_publish_status(product_name: str) -> str:
    """
    Get product publish status.
    """

    publish_status = {
        "laptop": "published",
        "mobile": "published",
        "monitor": "unpublished"
    }

    return publish_status.get(
        product_name.lower(),
        "Status not found"
    )

if __name__ == "__main__":
    mcp.run()