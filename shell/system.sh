usage()
{
    echo "Usage: $0 [options]"
    echo "$0 -d <name_folder> :  # create a folder"
    echo "$0 -f <name_file>   :  # create a file"
    exit 1
}

if [ $# -ne 2 ]; then
    usage
fi

TYPE="$1"
NAME="$2"

case "$TYPE" in
    -d)
        if [ -d "$NAME" ]; then
            echo "Directory '$NAME' already exists."
        else
            mkdir -p "$NAME"
            echo "Directory '$NAME' created."
        fi
        ;;
    -f)
        if [ -f "$NAME" ]; then
            echo "File '$NAME' already exists."
        else
            touch "$NAME"
            echo "File '$NAME' created."
        fi
        ;;
    *)
        usage
        ;;
esac