#include <SFML/Graphics.hpp>
#include <SFML/System.hpp>
#include <iostream>
#include <sstream>
#include <iomanip>
#include <chrono>
#include <thread>

class CountdownTimer {
private:
    sf::RenderWindow window;
    sf::Font font;
    
    // Timer state
    bool running;
    bool paused;
    int totalSeconds;
    int remainingSeconds;
    std::chrono::steady_clock::time_point endTime;
    
    // UI colors
    sf::Color bgColor;
    sf::Color displayBg;
    sf::Color displayFg;
    sf::Color buttonColor;
    
    // Input values
    int inputHours;
    int inputMinutes;
    int inputSeconds;
    int activeInput; // 0=hours, 1=minutes, 2=seconds
    
public:
    CountdownTimer() : window(sf::VideoMode(600, 500), "Countdown Timer"),
                       running(false), paused(false), totalSeconds(0),
                       remainingSeconds(0), inputHours(0), inputMinutes(0),
                       inputSeconds(0), activeInput(0) {
        
        // Load font (use system font)
        if (!font.loadFromFile("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")) {
            // Windows fallback
            if (!font.loadFromFile("C:\\Windows\\Fonts\\arial.ttf")) {
                std::cerr << "Error loading font!" << std::endl;
            }
        }
        
        // Colors
        bgColor = sf::Color(43, 43, 43);
        displayBg = sf::Color(26, 26, 46);
        displayFg = sf::Color(0, 255, 136);
        buttonColor = sf::Color(76, 175, 80);
        
        window.setFramerateLimit(60);
    }
    
    void run() {
        while (window.isOpen()) {
            handleEvents();
            update();
            render();
        }
    }
    
private:
    void handleEvents() {
        sf::Event event;
        while (window.pollEvent(event)) {
            if (event.type == sf::Event::Closed) {
                window.close();
            }
            
            if (event.type == sf::Event::MouseButtonPressed) {
                handleClick(event.mouseButton.x, event.mouseButton.y);
            }
            
            if (event.type == sf::Event::TextEntered) {
                handleTextInput(event.text.unicode);
            }
            
            if (event.type == sf::Event::KeyPressed) {
                if (event.key.code == sf::Keyboard::Tab) {
                    activeInput = (activeInput + 1) % 3;
                }
            }
        }
    }
    
    void handleClick(int x, int y) {
        // Start button (50, 400, 150, 60)
        if (x >= 50 && x <= 200 && y >= 400 && y <= 460 && !running) {
            startTimer();
        }
        
        // Pause button (225, 400, 150, 60)
        if (x >= 225 && x <= 375 && y >= 400 && y <= 460 && running) {
            pauseTimer();
        }
        
        // Reset button (400, 400, 150, 60)
        if (x >= 400 && x <= 550 && y >= 400 && y <= 460) {
            resetTimer();
        }
        
        // Input fields
        if (y >= 300 && y <= 340) {
            if (x >= 150 && x <= 220) activeInput = 0; // Hours
            else if (x >= 250 && x <= 320) activeInput = 1; // Minutes
            else if (x >= 350 && x <= 420) activeInput = 2; // Seconds
        }
        
        // Preset buttons
        if (y >= 350 && y <= 380) {
            if (x >= 100 && x <= 170) setPreset(0, 1, 0);      // 1 min
            else if (x >= 180 && x <= 250) setPreset(0, 5, 0);  // 5 min
            else if (x >= 260 && x <= 330) setPreset(0, 10, 0); // 10 min
            else if (x >= 340 && x <= 420) setPreset(0, 30, 0); // 30 min
        }
    }
    
    void handleTextInput(sf::Uint32 unicode) {
        if (!running && unicode >= '0' && unicode <= '9') {
            int digit = unicode - '0';
            
            if (activeInput == 0) { // Hours
                inputHours = (inputHours * 10 + digit) % 100;
                if (inputHours > 23) inputHours = 23;
            } else if (activeInput == 1) { // Minutes
                inputMinutes = (inputMinutes * 10 + digit) % 100;
                if (inputMinutes > 59) inputMinutes = 59;
            } else if (activeInput == 2) { // Seconds
                inputSeconds = (inputSeconds * 10 + digit) % 100;
                if (inputSeconds > 59) inputSeconds = 59;
            }
        }
        
        // Backspace
        if (unicode == 8 && !running) {
            if (activeInput == 0) inputHours = inputHours / 10;
            else if (activeInput == 1) inputMinutes = inputMinutes / 10;
            else if (activeInput == 2) inputSeconds = inputSeconds / 10;
        }
    }
    
    void update() {
        if (running && !paused) {
            auto now = std::chrono::steady_clock::now();
            auto remaining = std::chrono::duration_cast<std::chrono::seconds>(
                endTime - now
            ).count();
            
            if (remaining <= 0) {
                remainingSeconds = 0;
                running = false;
                std::cout << "⏰ Timer Complete!" << std::endl;
            } else {
                remainingSeconds = remaining;
            }
        }
    }
    
    void render() {
        window.clear(bgColor);
        
        // Title
        drawText("⏱ COUNTDOWN TIMER", 300, 30, 32, sf::Color::White, true);
        
        // Timer display background
        sf::RectangleShape displayBox(sf::Vector2f(500, 150));
        displayBox.setPosition(50, 80);
        displayBox.setFillColor(displayBg);
        displayBox.setOutlineThickness(3);
        displayBox.setOutlineColor(sf::Color(100, 100, 100));
        window.draw(displayBox);
        
        // Timer display
        std::string timeStr = formatTime(
            running ? remainingSeconds : (inputHours*3600 + inputMinutes*60 + inputSeconds)
        );
        drawText(timeStr, 300, 130, 80, displayFg, true);
        
        // Labels
        drawText("HOURS    MINUTES   SECONDS", 300, 210, 14, sf::Color(136, 204, 255), true);
        
        // Input labels
        drawText("Set Time:", 60, 270, 16, sf::Color::White, false);
        
        // Input boxes
        drawInputBox(150, 300, 70, 40, std::to_string(inputHours), activeInput == 0, !running);
        drawInputBox(250, 300, 70, 40, std::to_string(inputMinutes), activeInput == 1, !running);
        drawInputBox(350, 300, 70, 40, std::to_string(inputSeconds), activeInput == 2, !running);
        
        drawText("H", 185, 308, 14, sf::Color(200, 200, 200), true);
        drawText("M", 285, 308, 14, sf::Color(200, 200, 200), true);
        drawText("S", 385, 308, 14, sf::Color(200, 200, 200), true);
        
        // Preset buttons
        drawButton(100, 350, 70, 30, "1 min", sf::Color(85, 85, 85));
        drawButton(180, 350, 70, 30, "5 min", sf::Color(85, 85, 85));
        drawButton(260, 350, 70, 30, "10 min", sf::Color(85, 85, 85));
        drawButton(340, 350, 80, 30, "30 min", sf::Color(85, 85, 85));
        
        // Control buttons
        drawButton(50, 400, 150, 60, "START", sf::Color(76, 175, 80), !running);
        drawButton(225, 400, 150, 60, paused ? "RESUME" : "PAUSE", 
                   sf::Color(255, 152, 0), running);
        drawButton(400, 400, 150, 60, "RESET", sf::Color(33, 150, 243), true);
        
        // Status text
        std::string status = running ? (paused ? "Paused" : "Running...") : "Ready";
        sf::Color statusColor = running ? (paused ? sf::Color(255, 152, 0) : sf::Color(76, 175, 80)) 
                                        : sf::Color(170, 170, 170);
        drawText(status, 300, 470, 14, statusColor, true);
        
        window.display();
    }
    
    void drawText(const std::string& text, float x, float y, int size, 
                  sf::Color color, bool centered) {
        sf::Text txt;
        txt.setFont(font);
        txt.setString(text);
        txt.setCharacterSize(size);
        txt.setFillColor(color);
        
        if (centered) {
            sf::FloatRect bounds = txt.getLocalBounds();
            txt.setOrigin(bounds.width / 2, bounds.height / 2);
        }
        
        txt.setPosition(x, y);
        window.draw(txt);
    }
    
    void drawButton(float x, float y, float width, float height, 
                    const std::string& text, sf::Color color, bool enabled = true) {
        sf::RectangleShape button(sf::Vector2f(width, height));
        button.setPosition(x, y);
        button.setFillColor(enabled ? color : sf::Color(60, 60, 60));
        button.setOutlineThickness(2);
        button.setOutlineColor(sf::Color(100, 100, 100));
        window.draw(button);
        
        drawText(text, x + width/2, y + height/2 - 8, 16, sf::Color::White, true);
    }
    
    void drawInputBox(float x, float y, float width, float height,
                      const std::string& value, bool active, bool enabled) {
        sf::RectangleShape box(sf::Vector2f(width, height));
        box.setPosition(x, y);
        box.setFillColor(enabled ? sf::Color(60, 60, 60) : sf::Color(40, 40, 40));
        box.setOutlineThickness(active ? 3 : 2);
        box.setOutlineColor(active ? sf::Color(0, 150, 255) : sf::Color(100, 100, 100));
        window.draw(box);
        
        std::string displayValue = value;
        if (displayValue.length() < 2) displayValue = "0" + displayValue;
        if (displayValue == "00") displayValue = "0";
        
        drawText(displayValue, x + width/2, y + height/2 - 8, 20, 
                sf::Color::White, true);
    }
    
    std::string formatTime(int totalSecs) {
        int hours = totalSecs / 3600;
        int minutes = (totalSecs % 3600) / 60;
        int seconds = totalSecs % 60;
        
        std::ostringstream oss;
        oss << std::setfill('0') << std::setw(2) << hours << ":"
            << std::setfill('0') << std::setw(2) << minutes << ":"
            << std::setfill('0') << std::setw(2) << seconds;
        return oss.str();
    }
    
    void startTimer() {
        totalSeconds = inputHours * 3600 + inputMinutes * 60 + inputSeconds;
        
        if (totalSeconds <= 0) {
            std::cout << "Please set a valid time!" << std::endl;
            return;
        }
        
        remainingSeconds = totalSeconds;
        endTime = std::chrono::steady_clock::now() + std::chrono::seconds(totalSeconds);
        running = true;
        paused = false;
        
        std::cout << "Timer started: " << formatTime(totalSeconds) << std::endl;
    }
    
    void pauseTimer() {
        if (!running) return;
        
        paused = !paused;
        
        if (!paused) {
            // Resume: recalculate end time
            endTime = std::chrono::steady_clock::now() + 
                     std::chrono::seconds(remainingSeconds);
        }
    }
    
    void resetTimer() {
        running = false;
        paused = false;
        remainingSeconds = 0;
        inputHours = 0;
        inputMinutes = 0;
        inputSeconds = 0;
        
        std::cout << "Timer reset" << std::endl;
    }
    
    void setPreset(int h, int m, int s) {
        if (!running) {
            inputHours = h;
            inputMinutes = m;
            inputSeconds = s;
            std::cout << "Preset: " << m << " minutes" << std::endl;
        }
    }
};

int main() {
    CountdownTimer timer;
    timer.run();
    return 0;
}
