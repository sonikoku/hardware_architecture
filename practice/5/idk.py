import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('meow.csv')
valid_df = df[df['sensor_ok'] == 1]

print(f"Количество достоверных отсчётов: {len(valid_df)}")
print(valid_df.describe())

plt.figure(figsize=(10, 4))
plt.plot(valid_df['time_ms'] / 1000, valid_df['voltage'], label='voltage')
plt.axhline(3.0, color='red', linestyle='--', label='порог 3.0 В')

plt.title('Телеметрия с аналогового входа A0')
plt.xlabel('Время, с')
plt.ylabel('Напряжение, В')
plt.legend()
plt.grid(True)

plt.show()
