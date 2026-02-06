# Logseq MCP Server

A Model Context Protocol (MCP) server that enables integration with Logseq through FastMCP, providing tools for interacting with Logseq graphs, pages, and blocks.

## Features

- **Connection Management**: Validate connection to Logseq instances
- **Graph Operations**: Get current graph configurations and user settings
- **Page Management**: Retrieve pages, page blocks trees, and linked references
- **Block Operations**: Get blocks and block properties by UUID
- **Search Capabilities**:
  - Simple live queries
  - DSL queries for complex searches
  - Advanced Datascript queries with custom inputs

## Requirements

- Python 3.7+
- Logseq running with API enabled
- FastMCP framework
- Requests library
- python-dotenv

## Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Create a `.env` file with your Logseq API token:

```
LOGSEQ_API_TOKEN=your_logseq_api_token
```

## Usage

Run the MCP server:

```bash
python logseq_mcp.py
```

The server provides the following MCP tools:

### Connection Tools
- `check_connection`: Validates connection to Logseq
- `current_graph_configurations`: Gets current graph settings

### Data Retrieval Tools
- `get_block`: Retrieves block details by UUID
- `simple_search`: Searches pages/blocks/tasks using simple queries
- `dsl_query_search`: Executes DSL queries
- `datascript_query`: Runs advanced Datascript queries

## API Configuration

The server connects to Logseq at `http://localhost:12315/api` by default. You can customize the connection parameters in the `Logseq` class initialization.

## Example Queries

### DSL Query
```lisp
(or (page [[2026/01/16]]) (page [[2026/01/17]]))
```

### Datascript Query
```clojure
[:find (pull ?block [*])
 :in $ ?today
 :where
 [?block :block/marker ?marker]
 [(contains? #{"TODO" "LATER" "WAITING"} ?marker)]
 [?block :block/page ?p]
 [?p :block/journal? true]
 [?p :block/journal-day ?d]
 [(= ?d ?today)]]
```

## License

This project is open source and available under the MIT License.
