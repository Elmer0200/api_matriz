CREATE TABLE IF NOT EXISTS usuario (
  id INT NOT NULL AUTO_INCREMENT,
  username VARCHAR(120) NOT NULL,
  email VARCHAR(120) NULL,
  psw CHAR(64) NOT NULL,
  Apellidos VARCHAR(120) NOT NULL,
  Nombres VARCHAR(120) NOT NULL,
  PRIMARY KEY (id),
  UNIQUE KEY uq_usuario_username (username),
  UNIQUE KEY uq_usuario_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Usuarios de prueba (contraseñas: "12345" y "250482")
INSERT IGNORE INTO usuario (username, email, psw, Apellidos, Nombres) VALUES
('admin', 'admin@prueba.edu.pe', SHA2('12345', 256), 'SISTEMA', 'ADMIN'),
('elmer', 'quispeponce@unap.edu.pe', SHA2('250482', 256), 'QUISPE PONCE', 'ELMER GABRIEL'),
('invitado', 'invitado@prueba.edu.pe', SHA2('12345', 256), 'PRUEBA', 'INVITADO');