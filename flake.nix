{
  description = "Nekopoi extractor plugin for yt-dlp";

  inputs = {
    nixpkgs.url = "https://channels.nixos.org/nixpkgs-26.11/nixexprs.tar.zst";
  };

  outputs =
    { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
      pyproject = fromTOML (builtins.readFile ./pyproject.toml);

      inherit (pkgs) python3Packages;
    in
    {
      packages.${system}.default = python3Packages.buildPythonPackage {
        pname = pyproject.project.name;
        version = pyproject.project.version;
        pyproject = true;
        src = ./.;

        dontCheckRuntimeDeps = true;
        build-system = [ python3Packages.uv-build ];
        dependencies = [ python3Packages.yt-dlp ];
      };

      devShells.${system} = {
        default = self.packages.${system}.default.overrideAttrs (oldAttrs: {
          nativeBuildInputs =
            with pkgs;
            (oldAttrs.nativeBuildInputs or [ ])
            ++ [
              ruff
              # ty # optional
              uv
              yt-dlp
            ];
          shellHook = ''
            export PYTHONPATH="$PWD:$PYTHONPATH"
          '';
        });
        mitm = pkgs.mkShellNoCC { packages = [ pkgs.mitmproxy ]; };
      };
    };
}
