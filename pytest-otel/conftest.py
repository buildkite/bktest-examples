from opentelemetry.instrumentation.sqlite3 import SQLite3Instrumentor

# Instrument before the session starts; let the collector own the provider.
SQLite3Instrumentor().instrument()
