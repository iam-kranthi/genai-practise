from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "commerce-diagnosis-mcp-server"
)

@mcp.tool()
def find_product(search_text: str) -> str:
    """
    Find product by part number or keyword.
    """

    product_master = {
        "LAP123": {
            "part_number": "LAP123",
            "name": "Laptop Pro 15",
            "catentry_id": "10001"
        },
        "MOB456": {
            "part_number": "MOB456",
            "name": "Mobile X",
            "catentry_id": "10002"
        },
        "MON789": {
            "part_number": "MON789",
            "name": "Monitor HD",
            "catentry_id": "10003"
        }
    }

    search_text = search_text.upper()

    for part_number, product in product_master.items():
        if part_number in search_text:
            return str(product)

    return "Product not found"

@mcp.tool()
def get_stage_product_status(part_number: str) -> str:
    """
    Get product status from Stage environment.
    """

    stage_db = {
        "LAP123": {
            "exists": True,
            "buyable": True,
            "published": True,
            "mark_for_delete": False
        },
        "MOB456": {
            "exists": True,
            "buyable": True,
            "published": True,
            "mark_for_delete": False
        },
        "MON789": {
            "exists": True,
            "buyable": True,
            "published": True,
            "mark_for_delete": False
        }
    }

    return str(stage_db.get(part_number.upper(), {"exists": False}))

@mcp.tool()
def get_prod_product_status(part_number: str) -> str:
    """
    Get product status from Production environment.
    """

    prod_db = {
        "LAP123": {
            "exists": True,
            "buyable": False,
            "published": True,
            "mark_for_delete": False
        },
        "MOB456": {
            "exists": False
        },
        "MON789": {
            "exists": True,
            "buyable": True,
            "published": True,
            "mark_for_delete": True
        }
    }

    return str(prod_db.get(part_number.upper(), {"exists": False}))

@mcp.tool()
def compare_stage_prod(stage_data: str, prod_data: str) -> str:
    """
    Compare Stage and Production product status and identify issues.
    """

    issues = []

    if "'exists': True" in stage_data and "'exists': False" in prod_data:
        issues.append("Product exists in Stage but does not exist in Production.")

    if "'buyable': False" in prod_data:
        issues.append("Product is not buyable in Production.")

    if "'published': False" in prod_data:
        issues.append("Product is not published in Production.")

    if "'mark_for_delete': True" in prod_data:
        issues.append("Product is marked for delete in Production.")

    if not issues:
        issues.append("No issue found.")

    return str(
        {
            "issues": issues
        }
    )

if __name__ == "__main__":
    mcp.run()
