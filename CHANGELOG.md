# Changelog

All notable changes to `simaptic-pack-powershell-management` are documented here, in the
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format. Versions follow
[semver](https://semver.org): patch for a module fix, minor for a new module or
option, major for a removed or renamed module or a removed option.

## [1.0.3]

### Fixed

- All custom-generate modules still had `from empire` imports, causing `ModuleNotFoundError` at startup. Renamed to `from simaptic`.

## [1.0.2]

### Changed

- `spawnas` builds its `.bat` launcher with the module's own helper instead of instantiating the core `windows_launcher_bat` stager template; the generated output is unchanged. This removes the dependency on a core stager template that core is retiring.

## [1.0.1]

### Fixed

- Fixed `powershell/collection/stage_local_data` failing with `An object at the specified path ... does not exist` when a path held an 8.3 short name, as `$env:TEMP` (its default destination) often does for user names like `m.torres`. The module now expands `SourcePath` itself and passes `Compress-Archive` literal long-form source and destination paths.

## [1.0.0]

### Added

- Initial release: the `powershell-management` modules, split from Empire core.
