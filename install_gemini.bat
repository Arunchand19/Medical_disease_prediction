@echo off
echo Installing google-generativeai globally and locally...

echo Installing for current user...
pip install --user google-generativeai

echo Installing with python -m pip...
python -m pip install google-generativeai

echo Installing with py command...
py -m pip install google-generativeai

echo Upgrading existing installation...
pip install --upgrade google-generativeai

echo Installation complete!
pause