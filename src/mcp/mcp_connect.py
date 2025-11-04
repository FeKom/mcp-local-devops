from mcp import types
import mcp
from mcp.server.fastmcp import FastMCP

fast_mcp = FastMCP()

class MCPConnect:
    def __init__(self):
        self.client = mcp.Client()

    def connect(self):
        self.client.connect()

    def disconnect(self):
        self.client.disconnect()

    def get_client(self):
        return self.client