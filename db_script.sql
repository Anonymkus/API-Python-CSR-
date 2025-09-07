CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    login VARCHAR(24) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    user_role VARCHAR(24) NOT NULL,
    created_time TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS user_profiles (
    id SERIAL PRIMARY KEY,
    user_id INT NOT NULL,
    full_name VARCHAR(150) NOT NULL,
    age INT NOT NULL,
    birth_date DATE NOT NULL,
    CONSTRAINT fk_user
        FOREIGN KEY(user_id) REFERENCES users(id)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS avatars (
    id SERIAL PRIMARY KEY,
    user_id INT NOT NULL,
    image_url TEXT NOT NULL,
    CONSTRAINT fk_user_avatar
        FOREIGN KEY(user_id) REFERENCES users(id)
        ON DELETE CASCADE
);

INSERT INTO users (login, password_hash, user_role) 
VALUES ('default', '524c4964e82b0902d8319ba4f0c132f5', 'admin'); /*524c4964e82b0902d8319ba4f0c132f5*/

INSERT INTO user_profiles (user_id, full_name, age, birth_date) 
VALUES (1, 'Иван Иванович Иванов', 18, '2007-05-15');

INSERT INTO avatars (user_id, image_url) 
VALUES (1, 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRPfIyRK6wEh2_v3AHA-E5LI1zLkVdLL-ws5A&s');
