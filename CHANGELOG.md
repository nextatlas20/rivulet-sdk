# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.8.0] - 2026-10-02

### Added

- **stream**: add windowed aggregation support (`a6997cd`)
- introduce pluggable sink registry (`54860ff`)
- **buffer**: support spill-to-disk for oversized batches (`a7cef54`)
- **cli**: add rivulet validate subcommand (`d3d78cc`)

### Changed

- **codec**: split frame decoder and encoder interfaces (`ce2357b`)

### Performance

- **stream**: batch watermark updates per checkpoint (`2731e08`)
- **buffer**: reuse pooled byte buffers across flushes (`47a4171`)

### Fixed

- **buffer**: avoid double flush on shutdown (`9a4d0e7`)
- **stream**: correct off-by-one in tumbling window boundary (`3ce3f12`)
- **codec**: handle truncated varint headers (`c6fbd67`)

### Documentation

- document backpressure configuration (`373aac7`)
- **codec**: clarify endianness in frame format (`1980b5e`)

## [1.7.0] - 2026-08-14

### Added

- **stream**: add sliding window operator for finite keyed streams
- **cli**: expose `rivulet inspect` for checkpoint diagnostics

### Fixed

- **buffer**: release retained memory when a sink disconnects

## [1.6.1] - 2026-07-03

### Fixed

- **codec**: reject frames with mismatched payload lengths

## [1.6.0] - 2026-06-12

### Added

- initial public extraction of the Rivulet streaming primitives
