{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
	packages = with pkgs; [
		bashInteractive
		tmux
		python314
		uv
		gnumake
	];

	shellHook = ''
		export SHELL="${pkgs.bashInteractive}/bin/bash"
		export PS1=$'\n\001\e[32;1m\002[\u@\h:\w]\001\e[0m\002 \001\e[38;5;36;1m\002[ml-lrn]\001\e[38;5;41m\002\\$\001\e[0m\002 '
		export UV_CACHE_DIR=/mnt/data/slf/myownprojects/ml/ml-lrn/.cache/uv/
		export KAGGLE_CONFIG_DIR=/mnt/data/slf/myownprojects/ml/ml-lrn/.kaggle/
		export PROJECT_NAME="ml-lrn"

		wlcmmsg="You entering $PROJECT_NAME environment shell. Enjoy!"

		tmuxns() {
			if ! tmux has-session -t "$PROJECT_NAME" 2>/dev/null ; then
				tmux new-session -ds "$PROJECT_NAME" -n main 
				tmux new-window -t "$PROJECT_NAME" -n editor 
				tmux new-window -t "$PROJECT_NAME" -n background 
				#tmux send-keys -t "$PROJECT_NAME:main.0" "export PS1=''${PS1}; clear " C-m # FIX LATER
                #tmux split-window -ht "$PROJECT_NAME:background"
                #tmux set-window-option -t "$PROJECT_NAME:background" synchronize-panes on
				#tmux send-keys -t "$PROJECT_NAME:background.0" "export PS1=''${PS1}; clear" C-m # FIX LATER
                #tmux set-window-option -t "$PROJECT_NAME:background" synchronize-panes off
                #tmux send-keys -t "$PROJECT_NAME:background" "uv run jupyter-notebook --no-browser" C-m
				tmux send-keys -t "$PROJECT_NAME:editor" "nvim" C-m
			fi
			tmux display-message -t "$PROJECT_NAME" -d 2500 "$wlcmmsg"
			tmux attach-session -t "$PROJECT_NAME:main" 
		}

		alias tmuxa='tmux attach-session -t "$PROJECT_NAME"'
		alias tmuxk='tmux kill-session -t "$PROJECT_NAME"'

		echo "$wlcmmsg"
		tmuxns
		trap "tmuxk && echo \"[tmux session 'ml-lrn' has been killed]\"" EXIT
	'';

	env.LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath [
		pkgs.stdenv.cc.cc.lib
		pkgs.zlib
	];
}
