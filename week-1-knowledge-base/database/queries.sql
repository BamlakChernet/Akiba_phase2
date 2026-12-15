SELECT
    u.id,
    u.full_name,
    COUNT(d.id) AS total_documents
FROM users u
LEFT JOIN documents d ON u.id = d.author_id
GROUP BY u.id, u.full_name
ORDER BY total_documents DESC;
SELECT
    c.name AS category,
    COUNT(d.id) AS total_documents
FROM categories c
LEFT JOIN documents d ON c.id = d.category_id
GROUP BY c.id, c.name
ORDER BY total_documents DESC;

SELECT
    t.name AS tag,
    COUNT(dt.document_id) AS usage_count
FROM tags t
LEFT JOIN document_tags dt ON t.id = dt.tag_id
GROUP BY t.id, t.name
ORDER BY usage_count DESC;

SELECT
    u.full_name,
    u.email,
    COUNT(d.id) AS total_documents
FROM users u
JOIN documents d ON u.id = d.author_id
GROUP BY u.id, u.full_name, u.email
HAVING COUNT(d.id) > 3
ORDER BY total_documents DESC;
SELECT
    c.name AS category,
    COUNT(d.id) AS total_documents,
    COUNT(d.id) FILTER (WHERE d.status = 'published') AS published_documents,
    COUNT(d.id) FILTER (WHERE d.status = 'draft') AS draft_documents
FROM categories c
LEFT JOIN documents d ON c.id = d.category_id
GROUP BY c.id, c.name
ORDER BY total_documents DESC;
