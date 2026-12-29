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


-- Planned language metadata only. These tracks have no media and are not playable.
INSERT INTO title_audio_tracks (id, title_id, language_code, track_kind, track_status) VALUES
('30000000-0000-4000-8000-000000000001','20000000-0000-4000-8000-000000000001','hi','original','planned'),
('30000000-0000-4000-8000-000000000002','20000000-0000-4000-8000-000000000001','en','dub','planned'),
('30000000-0000-4000-8000-000000000003','20000000-0000-4000-8000-000000000001','bn','dub','planned'),
('30000000-0000-4000-8000-000000000004','20000000-0000-4000-8000-000000000001','ta','dub','planned'),
('30000000-0000-4000-8000-000000000005','20000000-0000-4000-8000-000000000001','te','dub','planned'),
('30000000-0000-4000-8000-000000000006','20000000-0000-4000-8000-000000000002','ko','original','planned'),
('30000000-0000-4000-8000-000000000007','20000000-0000-4000-8000-000000000002','hi','dub','planned'),
('30000000-0000-4000-8000-000000000008','20000000-0000-4000-8000-000000000002','en','dub','planned'),
('30000000-0000-4000-8000-000000000009','20000000-0000-4000-8000-000000000002','ta','dub','planned'),
('30000000-0000-4000-8000-000000000010','20000000-0000-4000-8000-000000000003','en','original','planned'),
('30000000-0000-4000-8000-000000000011','20000000-0000-4000-8000-000000000003','hi','dub','planned'),
('30000000-0000-4000-8000-000000000012','20000000-0000-4000-8000-000000000003','bn','dub','planned'),
('30000000-0000-4000-8000-000000000013','20000000-0000-4000-8000-000000000003','te','dub','planned'),
('30000000-0000-4000-8000-000000000014','20000000-0000-4000-8000-000000000004','ja','original','planned'),
('30000000-0000-4000-8000-000000000015','20000000-0000-4000-8000-000000000004','hi','dub','planned'),
('30000000-0000-4000-8000-000000000016','20000000-0000-4000-8000-000000000004','en','dub','planned'),
('30000000-0000-4000-8000-000000000017','20000000-0000-4000-8000-000000000004','ml','dub','planned'),
('30000000-0000-4000-8000-000000000018','20000000-0000-4000-8000-000000000005','bn','original','planned'),
('30000000-0000-4000-8000-000000000019','20000000-0000-4000-8000-000000000005','hi','dub','planned'),
('30000000-0000-4000-8000-000000000020','20000000-0000-4000-8000-000000000005','en','dub','planned'),
('30000000-0000-4000-8000-000000000021','20000000-0000-4000-8000-000000000005','as','dub','planned'),
('30000000-0000-4000-8000-000000000022','20000000-0000-4000-8000-000000000006','hi','original','planned'),
('30000000-0000-4000-8000-000000000023','20000000-0000-4000-8000-000000000006','en','dub','planned'),
('30000000-0000-4000-8000-000000000024','20000000-0000-4000-8000-000000000006','ta','dub','planned'),
('30000000-0000-4000-8000-000000000025','20000000-0000-4000-8000-000000000006','kn','dub','planned')
ON CONFLICT (title_id, language_code) DO NOTHING;

COMMIT;
