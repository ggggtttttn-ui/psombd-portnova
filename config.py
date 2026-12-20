# Частота дискретизации сигнала (Гц)
FS = 360

# Параметры полосового фильтра Баттерворта
FILTER_ORDER = 4
LOWCUT = 1.0
HIGHCUT = 35.0

# Параметры обнаружения экстрасистол
PREMATURE_THRESHOLD = 0.75
RR_WINDOW = 5

# Параметры поиска R-пиков
MIN_PEAK_DISTANCE = 0.25
PEAK_HEIGHT_MAD = 3.0
PEAK_PROMINENCE_MAD = 1.5
COMPENSATORY_PAUSE_THRESHOLD = 1.2