# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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
