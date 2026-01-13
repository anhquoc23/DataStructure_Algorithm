if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <script_to_execute>"
    echo "$0 - The script to be executed within the virtual environment."
    exit 1
fi

SCRIPT_TO_EXECUTE="$1"

# Get the workspace root directory
WORKSPACE_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

# Set PYTHONPATH to include workspace root
export PYTHONPATH="$WORKSPACE_ROOT:$PYTHONPATH"

python "$SCRIPT_TO_EXECUTE"