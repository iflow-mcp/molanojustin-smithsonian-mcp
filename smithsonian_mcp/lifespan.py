"""
Smithsonian Open Access MCP Server Lifespan Management

This module provides the server_lifespan function for FastMCP.
"""

from .server import server_lifespan, get_global_api_client

__all__ = ["server_lifespan", "get_global_api_client"]