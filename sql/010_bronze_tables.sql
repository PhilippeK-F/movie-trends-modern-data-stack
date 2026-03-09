CREATE TABLE IF NOT EXISTS bronze_movies (
  movie_id BIGINT PRIMARY KEY,
  title TEXT,
  release_date DATE,
  release_year INT,
  original_language TEXT,
  popularity DOUBLE PRECISION,
  vote_average DOUBLE PRECISION,
  vote_count INT,
  runtime INT,
  revenue BIGINT,
  budget BIGINT,
  genres TEXT
);