CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS mart;

CREATE TABLE IF NOT EXISTS raw.weather_hourly_json (
  id           BIGSERIAL PRIMARY KEY,
  collected_at TIMESTAMP NOT NULL DEFAULT NOW(),
  source       TEXT NOT NULL,
  payload      JSONB NOT NULL
);

CREATE TABLE IF NOT EXISTS mart.dim_location (
  location_id   SERIAL PRIMARY KEY,
  name          TEXT NOT NULL,
  latitude      NUMERIC(8,5) NOT NULL,
  longitude     NUMERIC(8,5) NOT NULL,
  timezone      TEXT NOT NULL,
  UNIQUE (latitude, longitude, timezone)
);

CREATE TABLE IF NOT EXISTS mart.fact_weather_hourly (
  location_id      INT NOT NULL REFERENCES mart.dim_location(location_id),
  ts               TIMESTAMP NOT NULL,
  temperature_c    NUMERIC(6,2),
  windspeed_kmh    NUMERIC(6,2),
  precipitation_mm NUMERIC(6,2),
  PRIMARY KEY (location_id, ts)
);
