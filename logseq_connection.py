import requests
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
import os
from typing import Optional, Any, NoReturn, Tuple, Dict, List
import json


mcp = FastMCP("Logseq Test")

class Logseq:
    """
    This is for connection to logseq for interaction
    using MCP Servers
    """
    def __init__(self,
            api_token: Optional[str] = None,
            protocol: Optional[str] = "http",
            host: Optional[str] = "localhost",
            port: Optional[int] = 12315
        ) -> None:
        self.api_token = api_token
        self.protocol = protocol
        self.host = host
        self.port = port

    def get_base_url(self):
        return f"{self.protocol}://{self.host}:{self.port}/api"

    def _get_headers(self) -> Dict[str, str]:
        if self.api_token is None:
            load_dotenv()
            self.api_token = os.getenv("LOGSEQ_API_TOKEN", "dummy_for_mcp")
        header = {
            "Content-Type": "application/json",
        }
        header["Authorization"] = f"Bearer {self.api_token}"
        return header

    def validate_payload(self,
                     method: str,
                     args: Optional[list] = None
                ) -> Dict[str, list]:
        payload = {
            "method": method,
            "args": args if args is not None else []
        }
        return payload

    def api_call(self, payload: dict) -> str:
        """Api Call"""
        try:
            response = requests.post(url = self.get_base_url(),
                                    headers = self._get_headers(),
                                    json = payload,
                                    timeout = 20)
            response.raise_for_status()
            # try:
            return response.json()
            # except:
            # return response.text
        except requests.exceptions.HTTPError as e:
            return e
        except requests.exceptions.ConnectionError as e:
            return e
        except requests.exceptions.RequestException as e:
            return f"An error occurred: {e}"

    def __get_values(self):
        """Hidden Block
        This method is used to get configuration values
        """
        print(self.get_base_url())
        print(self._get_headers())
        print(self.validate_payload(method="logseq.Editor.getCurrentPage"))

    def _validate_connection(self) -> str|Any:
        payload = self.validate_payload(method = "logseq.App.getCurrentGraph")
        resp = self.api_call(payload=payload)
        return f"{resp.get("name")}@{resp.get('path')}" if isinstance(resp, dict) else resp

    def get_all_pages(self) -> dict:
        """Get all pages in the current graph."""
        payload = self.validate_payload(method = "logseq.App.getAllPages")
        resp = self.api_call(payload=payload)
        return resp

    def get_current_block(self) -> dict:
        """Get the current page."""
        payload = self.validate_payload(method = "logseq.Editor.getCurrentBlock")
        resp = self.api_call(payload=payload)
        return resp

    def open_external_link(self, url: str) -> dict:
        """Get the current page."""
        payload = self.validate_payload(
            method = "logseq.App.openExternalLink",
            args = [url]
            )
        resp = self.api_call(payload=payload)
        return resp

    def get_current_graph_configs(self) -> dict:
        """Get the current page."""
        payload = self.validate_payload(method = "logseq.App.getCurrentGraphConfigs")
        resp = self.api_call(payload=payload)
        return resp

    def get_user_configuration(self) -> dict:
        """Get the current page."""
        payload = self.validate_payload(method = "logseq.App.getUserConfigs")
        resp = self.api_call(payload=payload)
        return resp

    def get_template(self, template_name: str) -> Any:
        """Get the current page."""
        payload = self.validate_payload(
            method = "logseq.App.getTemplate",
            args = [template_name]
            )
        resp = self.api_call(payload=payload)
        return resp

    ########### PAGE ################
    def get_page(self, page_identity: str) -> Any:
        """Get Block by block/uuid.
        Args:
            page_identity (str): Page/uuid.
        Returns:
            Any: Block.
        """
        payload = self.validate_payload(
            method = "logseq.Editor.getPage",
            args = [page_identity]
            )
        resp = self.api_call(payload=payload)
        return resp

    def get_page_blocks_tree(self, page_identity: str) -> Any:
        """Get Block by block/uuid.
        Args:
            page_identity (str): Page/uuid.
        Returns:
            Any: Block.
        """
        payload = self.validate_payload(
            method = "logseq.Editor.getPageBlocksTree",
            args = [page_identity]
            )
        resp = self.api_call(payload=payload)
        return resp

    def get_page_linked_references(self, page_identity: str) -> Any:
        """Get Block by block/uuid.
        Args:
            page_identity (str): Page/uuid.
        Returns:
            Any: Block.
        """
        payload = self.validate_payload(
            method = "logseq.Editor.getPageLinkedReferences",
            args = [page_identity]
            )
        resp = self.api_call(payload=payload)
        return resp

    ############# BLOCK ############
    def get_block(self, block_identity: str) -> Any:
        """Get Block by block/uuid.
        Args:
            block_identity (str): Block/uuid.
        Returns:
            Any: Block.
        """
        payload = self.validate_payload(
            method = "logseq.Editor.getBlock",
            args = [block_identity]
            )
        resp = self.api_call(payload=payload)
        return resp

    def get_block_properties(self, block_identity: str) -> Any:
        """Get Block by block/uuid.
        Args:
            block_identity (str): Block/uuid.
        Example:
            "696b53bc-906d-47b7-b7b7-278c9ec2a476"
        Returns:
            Any: Block.
        """
        payload = self.validate_payload(
            method = "logseq.Editor.getBlockProperties",
            args = [block_identity]
            )
        resp = self.api_call(payload=payload)
        return resp

    ################ SEARCH ###########
    def search_block(self, query: str) -> Any:
        """Get the current page."""
        payload = self.validate_payload(
            method = "logseq.Editor.search",
            args = [query]
            )
        resp = self.api_call(payload=payload)
        return resp

    def run_dsl_query(self, query: str) -> list:
        """Query Using DSL
        Args:
            query: The query to run
        Example:
            (or (page [[2026/01/16]]) (page [[2026/01/17]]))
        Returns:
            The result of the query
        """
        payload = self.validate_payload(
            method = "logseq.DB.q",
            args = [query]
            )
        resp = self.api_call(payload=payload)
        return resp

    def run_datascript_query(self, query: str, inputs: list) -> list:
        """
        Query Using Datascript Advanced Query
        Args:
            query: the query string to run
            inputs: list of inputs
        Example:
            query = [:find (pull ?block [*])
                    :in $ ?start ?next
                    :where
                    [?block :block/marker ?marker]
                    [(contains? #{"TODO" "LATER" "WAITING"} ?marker)]
                    [?block :block/page ?p]
                    [?p :block/journal? true]
                    [?p :block/journal-day ?d]
                    (not [?block :block/scheduled _])
                    (not [?block :block/deadline _])
                    [(>= ?d ?start)]
                    [(< ?d ?next)]]
            inputs = ["-:1m", ":1w"]
        Return:
            Result List
        """
        payload = self.validate_payload(
            method = "logseq.DB.datascriptQuery",
            args = [query, *inputs]
            )
        resp = self.api_call(payload=payload)
        return resp

    # logseq.App.getInfo

if __name__ == "__main__":
    mcp.run("stdio")
