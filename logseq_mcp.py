from mcp.server.fastmcp import FastMCP
from logseq_connection import Logseq
from typing import Any

mcp = FastMCP("Logseq Notes")


logseq = Logseq()

@mcp.tool(name = "check_connection",
          description="This tool is to check if there a valid connection established")
def check_connection():
    return_value = logseq._validate_connection()
    return return_value

@mcp.tool(name = "current_graph_configurations",
          description="This tool is to Get current Graph Configurations")
def check_connection():
    return_value = logseq.get_current_graph_configs()
    return return_value

@mcp.tool(name = "get_block",
          description="Given the block/uuid, gets the details")
def get_block(block_identity: str) -> Any:
    return_value = logseq.get_block(block_identity)
    return return_value

##### Search
@mcp.tool(name = "simple_search")
def search_block(query_term: str) -> Any:
    """
    This tool is to search using Logseq Simple Live queries
    Args:
        query_term (str): This to search page/block/task
    Example:
        <query_term>
    """
    return_value = logseq.search_block(query_term)
    return return_value

@mcp.tool(name = "dsl_query_search")
def dsl_search(query_condition: str) -> Any:
    """Query Using DSL
        Args:
            query_condition: The query to run
        Example:
            query_condition = (or (page [[2026/01/16]]) (page [[2026/01/17]]))
        Returns:
            The result of the query
        """
    return_value = logseq.run_dsl_query(query_condition)
    return return_value

@mcp.tool(name = "datascript_query")
def datascript_search(query: str, inputs: list) -> Any:
    """Query Using Datascript Advanced Query
        Args:
            query: the query string to run
            inputs: list of inputs
        Example:
            query = [:find (pull ?block [*])
                    :in $ ?today
                    :where
                    [?block :block/marker ?marker]
                    [(contains? #{"TODO" "LATER" "WAITING"} ?marker)]
                    [?block :block/page ?p]
                    (not [?block :block/scheduled _])
                    (not [?block :block/deadline _])
                    [?p :block/journal? true]
                    [?p :block/journal-day ?d]
                    [(= ?d ?today)]]
            inputs = [":today"]
        Return:
            Result List
    """
    return_value = logseq.run_datascript_query(query, inputs)
    return return_value


if __name__ == "__main__":
    mcp.run("stdio")
    # check_connection()
