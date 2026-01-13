if [ -d "venv" ]; then
echo "Activating virtual environment..."
else
echo "Creating virtual environment..."
python -m venv venv
fi

if [ -z "$VIRTUAL_ENV" ]; then
source venv/Scripts/activate
else
echo "Virtual environment already activated."
fi