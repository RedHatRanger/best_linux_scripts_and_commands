#!/usr/bin/env bash

# =============================
# Pre-Flight Check for 'pv' (requireed for real progress bar)
# =============================
if ! command -v pv >/dev/null 2>&1; then
    echo ""
    echo "ERROR: 'pv' is not installed, but this script requires it to show"
    echo "real extraction progress for vscode-server."
    echo ""
    echo "Please install it (requires EPEL):"
    echo " sudo yum install pv --enablerepo *EPEL*"
    echo ""
    echo "Once pv is installed, re-run this script."
    exit 1
fi

# =============================
# Variables
# =============================
SRC_TAR="/<share>/vscode-server.tar.gz"

# =============================
# Progress Bar Function
# =============================
progress_bar() {
  local duration=$1
  local interval=1
  local elapsed=0
  local width=40

  printf "\033[s" # Save cursor position

  while [ $elapsed -le $duration ]; do
    percent=$((elapsed * 100 / duration))
    filled=$((percent * width / 100))
    empty=$((width - filled))

    bar=$(printf "%${filled}s" | tr ' ' '#')
    bar="$bar$(printf "%${empty}s")"


    printf "\033[u"         # Restore cursor
    printf "                                        " # Clear the line
    printf "\033[u"         # Restore cursor after clearing
    printf "[%s] %d%%" "$bar" "$percent"

    sleep $interval
    elapsed=$((elapsed + interval))
  done

  printf "\n"
}

# =============================
# Root Check
# =============================
if [[ "$EUID" == 0 ]]; then
  echo "This script should not be run as root."
  echo "Please run it with a standard user account."
  exit 1
fi

echo " "

# =============================
# User Warning
# =============================
echo -e "** Warning: This will kill ALL of your running 'vscode-server' sessions... **
"
echo "Press [Enter] to INSTALL VSCODE-SERVER..."
echo "OR"
echo "Press [Ctrl+C] to CANCEL..."
read
echo " "
clear

# =============================
# Stop Existing vscode-server Sessions
# =============================
echo "Stopping vscode-server sessions for the current user..."
pkill -9 -f vscode-server 2>/dev/null
progress_bar 3

clear
echo -e "Stopping vscode-server sessions for the current user...DONE"
sleep 1

# =============================
# Backup ~/.vscode-server
# =============================
if [[ -d ~/.vscode-server ]]; then
    backup_name="$HOME/.vscode-server.backup.$(date +%Y%m%d_%H%M%S)"
    echo "Creating backup of current extensions at $backup_name..."
    progress_bar 3

    mv ~/.vscode-server "$backup_name"

    clear
    echo -e "Stopping vscode-server sessions for the current user...DONE"
    echo -e "Creating backup of current extensions at $backup_name...DONE"
fi

# =============================
# Remove Old vscode-server Extensions
# =============================
echo "Removing old vscode extensions..."
progress_bar 5
rm -rf ~/.vscode-server

clear
echo -e "Stopping vscode-server sessions for the current user...DONE"
echo -e "Creating backup of current extensions at $backup_name...DONE"
echo -e "Removing old vscode extensions...DONE"

# =============================
# Extract New vscode-server Extensions
# =============================
echo "Extracting the new vscode extensions..."
echo "Running: tar -xzf $SRC_TAR --no-same-owner -C ~/"
echo "Please wait... This will take approximately 5–6 minutes to complete..."

pv "$SRC_TAR" | tar -xz --no-same-owner -C ~/ 

clear
echo "Completed installation of VSCode Extensions."
echo "You can now connect using Remote - SSH in VS Code."
