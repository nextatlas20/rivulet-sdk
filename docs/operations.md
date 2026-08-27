# Operations

Backpressure and checkpoint tuning notes for Rivulet deployments.
## Backpressure

Set `RIVULET_BUFFER_HIGH_WATER` to cap queued records per sink.