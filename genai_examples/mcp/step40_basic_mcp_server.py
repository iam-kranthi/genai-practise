from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "basic-product-server"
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

if __name__ == "__main__":
    mcp.run()