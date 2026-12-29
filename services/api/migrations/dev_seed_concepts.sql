-- Optional development-only demo seed. Never run in production.
-- Uses fictional concepts and deliberately creates no licenses or playable tracks.

BEGIN;

INSERT INTO languages (code, name) VALUES
('hi', 'Hindi'), ('bn', 'Bengali'), ('ta', 'Tamil'), ('te', 'Telugu'),
('mr', 'Marathi'), ('gu', 'Gujarati'), ('kn', 'Kannada'), ('ml', 'Malayalam'),
('en', 'English'), ('ko', 'Korean'), ('ja', 'Japanese'), ('as', 'Assamese')
ON CONFLICT (code) DO NOTHING;

INSERT INTO genres (id, slug, name) VALUES
('10000000-0000-4000-8000-000000000001', 'drama', 'Drama'),
('10000000-0000-4000-8000-000000000002', 'k-drama', 'K-drama'),
('10000000-0000-4000-8000-000000000003', 'sci-fi', 'Sci-fi'),
('10000000-0000-4000-8000-000000000004', 'animation', 'Animation'),
('10000000-0000-4000-8000-000000000005', 'documentary', 'Documentary')
ON CONFLICT (slug) DO NOTHING;

INSERT INTO titles
(id, slug, title_name, content_type, original_language_code, synopsis, lifecycle_status)
VALUES
('20000000-0000-4000-8000-000000000001', 'beyond-the-monsoon', 'Beyond the Monsoon', 'movie', 'hi', 'Fictional JANGMI catalogue concept.', 'concept'),
('20000000-0000-4000-8000-000000000002', 'neon-seoul', 'Neon Seoul', 'series', 'ko', 'Fictional JANGMI catalogue concept.', 'concept'),
('20000000-0000-4000-8000-000000000003', 'the-last-orbit', 'The Last Orbit', 'movie', 'en', 'Fictional JANGMI catalogue concept.', 'concept'),
('20000000-0000-4000-8000-000000000004', 'paper-kingdom', 'Paper Kingdom', 'movie', 'ja', 'Fictional JANGMI catalogue concept.', 'concept'),
('20000000-0000-4000-8000-000000000005', 'river-of-stars', 'River of Stars', 'documentary', 'bn', 'Fictional JANGMI catalogue concept.', 'concept'),
('20000000-0000-4000-8000-000000000006', 'little-big-worlds', 'Little Big Worlds', 'series', 'hi', 'Fictional JANGMI catalogue concept.', 'concept')
ON CONFLICT (slug) DO NOTHING;

COMMIT;
