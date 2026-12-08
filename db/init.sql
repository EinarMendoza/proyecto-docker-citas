SET NAMES utf8mb4;

CREATE TABLE IF NOT EXISTS citas (
  id           INT AUTO_INCREMENT PRIMARY KEY,
  solicitante  VARCHAR(100) NOT NULL,
  motivo       VARCHAR(200) NOT NULL,
  fecha        DATE         NOT NULL,
  hora         TIME         NOT NULL,
  creado_en    TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
  UNIQUE KEY uq_fecha_hora (fecha, hora)   -- no se permiten dos citas a la misma hora
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO citas (solicitante, motivo, fecha, hora) VALUES
  ('María González', 'Revisión de matrícula', '2026-12-09', '09:00'),
  ('Carlos Pérez', 'Asesoría de proyecto final', '2026-12-09', '10:30'),
  ('Ana Rodríguez', 'Entrega de documentos', '2026-12-10', '14:00');
