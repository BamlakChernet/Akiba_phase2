
CREATE INDEX idx_documents_author_id
ON documents(author_id);

CREATE INDEX idx_documents_category_id
ON documents(category_id);


CREATE INDEX idx_documents_status
ON documents(status);


CREATE INDEX idx_document_tags_tag_id
ON document_tags(tag_id);
