INSERT INTO users (full_name, email, password_hash, role)
VALUES
('Alice Johnson', 'alice@example.com', 'hash_alice', 'admin'),
('Bob Smith', 'bob@example.com', 'hash_bob', 'editor'),
('Carol Davis', 'carol@example.com', 'hash_carol', 'editor'),
('David Brown', 'david@example.com', 'hash_david', 'user'),
('Eva Wilson', 'eva@example.com', 'hash_eva', 'user');
INSERT INTO categories (name, description)
VALUES
('Getting Started', 'Guides for new users'),
('Account Help', 'Account management and settings'),
('Payments', 'Billing and payment support'),
('Security', 'Security and privacy information'),
('Troubleshooting', 'Solutions to common problems');

INSERT INTO tags (name)
VALUES
('beginner'),
('account'),
('password'),
('security'),
('billing'),
('payment'),
('profile'),
('login'),
('technical'),
('guide');

INSERT INTO documents
(title, slug, content, status, author_id, category_id)
SELECT
    v.title,
    v.slug,
    v.content,
    v.status,
    u.id,
    c.id
FROM (VALUES
    ('Welcome to Our Platform', 'welcome-platform', 'Introduction to the knowledge base platform.', 'published', 'alice@example.com', 'Getting Started'),
    ('Creating Your First Account', 'creating-account', 'Steps for creating a new account.', 'published', 'alice@example.com', 'Getting Started'),
    ('Navigating the Dashboard', 'navigating-dashboard', 'Learn how to use the dashboard.', 'published', 'bob@example.com', 'Getting Started'),
    ('Updating Your Profile', 'updating-profile', 'How to update personal profile information.', 'published', 'bob@example.com', 'Account Help'),
    ('Changing Your Email Address', 'changing-email', 'Instructions for changing your registered email.', 'published', 'carol@example.com', 'Account Help'),
    ('Resetting Your Password', 'resetting-password', 'Steps to reset a forgotten password.', 'published', 'alice@example.com', 'Account Help'),
    ('Managing Account Settings', 'account-settings', 'How to manage account preferences.', 'draft', 'david@example.com', 'Account Help'),
    ('Understanding Your Invoice', 'understanding-invoice', 'A guide to reading your invoice.', 'published', 'carol@example.com', 'Payments'),
    ('Updating Payment Methods', 'updating-payment-methods', 'How to update payment information.', 'published', 'bob@example.com', 'Payments'),
    ('Resolving Failed Payments', 'resolving-failed-payments', 'Steps for resolving payment failures.', 'published', 'eva@example.com', 'Payments'),
    ('Payment Refund Policy', 'refund-policy', 'Information about payment refunds.', 'draft', 'alice@example.com', 'Payments'),
    ('Creating a Strong Password', 'strong-password', 'Best practices for creating secure passwords.', 'published', 'carol@example.com', 'Security'),
    ('Two Factor Authentication', 'two-factor-authentication', 'How to enable two factor authentication.', 'published', 'alice@example.com', 'Security'),
    ('Protecting Your Account', 'protecting-account', 'Tips for keeping your account secure.', 'published', 'david@example.com', 'Security'),
    ('Recognizing Suspicious Activity', 'suspicious-activity', 'How to identify suspicious account activity.', 'published', 'eva@example.com', 'Security'),
    ('Fixing Login Problems', 'fixing-login-problems', 'Solutions to common login issues.', 'published', 'bob@example.com', 'Troubleshooting'),
    ('Website Loading Issues', 'website-loading-issues', 'How to resolve website loading problems.', 'published', 'carol@example.com', 'Troubleshooting'),
    ('Clearing Browser Cache', 'clearing-browser-cache', 'Steps for clearing browser cache.', 'published', 'david@example.com', 'Troubleshooting'),
    ('Resolving Profile Errors', 'resolving-profile-errors', 'How to fix profile update errors.', 'draft', 'eva@example.com', 'Troubleshooting'),
    ('Contacting Customer Support', 'contacting-support', 'How to reach the customer support team.', 'published', 'alice@example.com', 'Getting Started')
) AS v(title, slug, content, status, email, category_name)
JOIN users u ON u.email = v.email
JOIN categories c ON c.name = v.category_name;
INSERT INTO document_tags (document_id, tag_id)
SELECT d.id, t.id
FROM (VALUES
    ('welcome-platform', 'beginner'),
    ('welcome-platform', 'guide'),
    ('creating-account', 'beginner'),
    ('creating-account', 'account'),
    ('navigating-dashboard', 'guide'),
    ('updating-profile', 'profile'),
    ('updating-profile', 'account'),
    ('changing-email', 'account'),
    ('resetting-password', 'password'),
    ('resetting-password', 'account'),
    ('account-settings', 'account'),
    ('understanding-invoice', 'billing'),
    ('updating-payment-methods', 'payment'),
    ('updating-payment-methods', 'billing'),
    ('resolving-failed-payments', 'payment'),
    ('refund-policy', 'billing'),
    ('strong-password', 'password'),
    ('strong-password', 'security'),
    ('two-factor-authentication', 'security'),
    ('protecting-account', 'security'),
    ('suspicious-activity', 'security'),
    ('fixing-login-problems', 'login'),
    ('website-loading-issues', 'technical'),
    ('clearing-browser-cache', 'technical'),
    ('resolving-profile-errors', 'profile'),
    ('contacting-support', 'guide')
) AS v(slug, tag_name)
JOIN documents d ON d.slug = v.slug
JOIN tags t ON t.name = v.tag_name;
