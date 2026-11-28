{
  description = "Sleep, power-off, charging and boot animation images for the Boox Go 7";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";

  outputs =
    { self, nixpkgs }:
    let
      forAll =
        f:
        nixpkgs.lib.genAttrs [ "x86_64-linux" "aarch64-linux" "aarch64-darwin" ] (
          system: f system nixpkgs.legacyPackages.${system}
        );
    in
    {
      packages = forAll (
        system: pkgs: {
          default =
            pkgs.runCommand "onyx-screens"
              { nativeBuildInputs = [ (pkgs.python3.withPackages (ps: [ ps.pillow ])) ]; }
              ''
                mkdir $out
                python3 ${./build.py} ${./src} $out ${pkgs.dejavu_fonts}/share/fonts/truetype/DejaVuSansMono.ttf
              '';
        }
      );

      checks = forAll (
        system: pkgs: {
          prebuilt = pkgs.runCommand "onyx-screens-prebuilt" { } ''
            diff -rq ${./prebuilt} ${self.packages.${system}.default} || exit 1
            touch $out
          '';
        }
      );
    };
}
