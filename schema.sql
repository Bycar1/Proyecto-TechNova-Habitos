CREATE DATABASE IF NOT EXISTS technova_habitos;
USE technova_habitos;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE habitos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT,
    nombre VARCHAR(100) NOT NULL,
    frecuencia VARCHAR(50),
    meta VARCHAR(100),
    racha_actual INT DEFAULT 0,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

CREATE TABLE cumplimientos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    habito_id INT,
    fecha_cumplimiento TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (habito_id) REFERENCES habitos(id)
);