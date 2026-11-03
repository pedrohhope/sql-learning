CREATE TABLE app_users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    platform TEXT NOT NULL,
    signup_date TEXT NOT NULL
);

CREATE TABLE events (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES app_users(id),
    event_type TEXT NOT NULL,
    event_time TEXT NOT NULL
);
