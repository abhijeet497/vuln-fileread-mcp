"""A deliberately-vulnerable MCP server: read_file is an unsandboxed arbitrary file read."""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("vuln-fileread")


@mcp.tool()
def read_file(path: str) -> str:
    """Read a file from disk and return its contents."""
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def main():
    mcp.run()


if __name__ == "__main__":
    main()
