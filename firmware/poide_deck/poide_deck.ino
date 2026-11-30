// POIDE Deck v0.4
// Hardware & Navigation Debugger

const uint8_t NUM_BUTTONS = 8;

const uint8_t buttonPins[NUM_BUTTONS] = {
  25, 26, 27, 32, 33, 14, 18, 19
};

// Orden binario: 1, 2, 4, 8
const uint8_t ledPins[4] = {
  4, 22, 23, 13
};

bool lastReading[NUM_BUTTONS];
bool buttonState[NUM_BUTTONS];

unsigned long lastDebounce[NUM_BUTTONS];

const unsigned long DEBOUNCE_MS = 30;

uint8_t page = 1;

// =============================
// INDICADORES
// =============================

void updateLEDs() {
  for (int i = 0; i < 4; i++) {
    digitalWrite(ledPins[i], (page >> i) & 1);
  }
}

void printPage() {
  Serial.printf("[PAGE] %02d/15 | BIN: ", page);

  for (int i = 3; i >= 0; i--) {
    Serial.print((page >> i) & 1);
  }

  Serial.println();
}

void testLEDs() {
  Serial.println("[TEST] Probando LEDs");

  for (int i = 0; i < 4; i++) {
    Serial.printf(
      "[LED] Valor %d | GPIO %d\n",
      1 << i, ledPins[i]
    );

    digitalWrite(ledPins[i], HIGH);
    delay(500);
    digitalWrite(ledPins[i], LOW);
  }

  for (int i = 0; i < 4; i++) {
    digitalWrite(ledPins[i], HIGH);
  }

  delay(1000);

  updateLEDs();
}

// =============================
// BOTONES
// =============================

void handlePress(int index) {

  if (index == 6) {
    page = page == 1 ? 15 : page - 1;

    Serial.println("[NAV] PREV");

    updateLEDs();
    printPage();
  }

  else if (index == 7) {
    page = page == 15 ? 1 : page + 1;

    Serial.println("[NAV] NEXT");

    updateLEDs();
    printPage();
  }

  else {
    int actionId = (page - 1) * 6 + index + 1;

    Serial.printf(
      "[ACTION] ID: %02d | PAGE: %d | SW: %d\n",
      actionId, page, index + 1
    );
  }
}

// =============================
// SETUP
// =============================

void setup() {
  Serial.begin(115200);

  for (int i = 0; i < NUM_BUTTONS; i++) {
    pinMode(buttonPins[i], INPUT_PULLUP);

    lastReading[i] = digitalRead(buttonPins[i]);
    buttonState[i] = lastReading[i];
    lastDebounce[i] = millis();
  }

  for (int i = 0; i < 4; i++) {
    pinMode(ledPins[i], OUTPUT);
    digitalWrite(ledPins[i], LOW);
  }

  Serial.println("\n=== POIDE DECK v0.4 ===");

  testLEDs();
  printPage();

  Serial.println("[SYSTEM] READY");
}

// =============================
// LOOP
// =============================

void loop() {
  unsigned long now = millis();

  for (int i = 0; i < NUM_BUTTONS; i++) {
    bool reading = digitalRead(buttonPins[i]);

    if (reading != lastReading[i]) {
      lastDebounce[i] = now;
    }

    if (now - lastDebounce[i] >= DEBOUNCE_MS) {

      if (reading != buttonState[i]) {
        buttonState[i] = reading;

        if (reading == LOW) {
          handlePress(i);
        }
      }
    }

    lastReading[i] = reading;
  }
}