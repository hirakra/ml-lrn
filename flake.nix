{
	description = "Learning Machine Learning Projects";

	inputs = {
		nixpkgs.url = "github:nixos/nixpkgs/nixos-26.11";
	};

	outputs = { self, nixpkgs, ... }:
		let
			system = "x86_64-linux";
			pkgs = nixpkgs.legacyPackages.${system};
		in
	{
		devShells.${system}.default = (import ./shell.nix { inherit pkgs; });
	};
}
