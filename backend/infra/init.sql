CREATE TABLE IF NOT EXISTS users(
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    surname VARCHAR(100) NOT NULL,
    address VARCHAR(255)
);

INSERT INTO users (name, email, surname, address) 
VALUES
   ('Alan','asd@hotmail.com', 'Pérez', 'Ciudad de México'),
   ('Carlos', 'carlos.asds@gmail.com', 'García', 'Támpico Tamaulipas'),
   ('Romelia', 'rome.asd@gmail.com', 'Matuz', 'Oaxaca'),
   ('Daniel', 'danieaswd@gmail.com', 'Chuc', 'Tabasco'),
   ('Jose', 'jluasdasv@gmail.com', 'Revilla', 'Chihuahua MX');

