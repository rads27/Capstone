#include <FL/Fl.H>
#include <FL/Fl_Window.H>
#include <FL/Fl_Box.H>
#include <FL/Fl_Button.H>
#include <FL/Fl_Int_Input.H>
#include <FL/fl_draw.H>
#include <chrono>
#include <sstream>
#include <iomanip>
#include <iostream>

class CountdownTimer : public Fl_Window {
private:
    // UI Components
    Fl_Box* displayLabel;
    Fl_Int_Input* hoursInput;
    Fl_Int_Input* minutesInput;
    Fl_Int_Input* secondsInput;
    Fl_Button* startBtn;
    Fl_Button* pauseBtn;
    Fl_Button* resetBtn;
    Fl_Button* preset1Btn;
    Fl_Button* preset5Btn;
    Fl_Button* preset10Btn;
    Fl_Button* preset30Btn;
    Fl_Box* statusLabel;
    
    // Timer state
    bool running;
    bool paused;
    int remainingSeconds;
    std::chrono::steady_clock::time_point endTime;
    
public:
    CountdownTimer() : Fl_Window(600, 550, "Countdown Timer") {
        running = false;
        paused = false;
        remainingSeconds = 0;
        
        // Set window color
        color(FL_DARK2);
        
        // Title
        Fl_Box* title = new Fl_Box(150, 20, 300, 40, "⏱ COUNTDOWN TIMER");
        title->labelsize(24);
        title->labelfont(FL_BOLD);
        title->labelcolor(FL_WHITE);
        
        // Display
        displayLabel = new Fl_Box(50, 80, 500, 100, "00:00:00");
        displayLabel->box(FL_DOWN_BOX);
        displayLabel->labelsize(60);
        displayLabel->labelfont(FL_BOLD);
        displayLabel->labelcolor(FL_GREEN);
        displayLabel->color(FL_BLACK);
        
        // Labels
        Fl_Box* timeLabels = new Fl_Box(150, 190, 300, 20, "HOURS    MINUTES    SECONDS");
        timeLabels->labelsize(12);
        timeLabels->labelcolor(FL_CYAN);
        
        // Input label
        Fl_Box* inputLabel = new Fl_Box(50, 230, 80, 30, "Set Time:");
        inputLabel->labelsize(14);
        inputLabel->labelfont(FL_BOLD);
        inputLabel->labelcolor(FL_WHITE);
        
        // Input fields
        hoursInput = new Fl_Int_Input(150, 230, 80, 35, "H:");
        hoursInput->value("0");
        hoursInput->textsize(18);
        hoursInput->maximum_size(2);
        
        minutesInput = new Fl_Int_Input(260, 230, 80, 35, "M:");
        minutesInput->value("0");
        minutesInput->textsize(18);
        minutesInput->maximum_size(2);
        
        secondsInput = new Fl_Int_Input(370, 230, 80, 35, "S:");
        secondsInput->value("0");
        secondsInput->textsize(18);
        secondsInput->maximum_size(2);
        
        // Preset buttons
        Fl_Box* presetLabel = new Fl_Box(200, 280, 200, 20, "Quick Presets:");
        presetLabel->labelsize(12);
        presetLabel->labelcolor(FL_WHITE);
        
        preset1Btn = new Fl_Button(130, 310, 80, 30, "1 Min");
        preset1Btn->callback(preset1_cb, this);
        preset1Btn->color(FL_DARK3);
        preset1Btn->labelcolor(FL_WHITE);
        
        preset5Btn = new Fl_Button(220, 310, 80, 30, "5 Min");
        preset5Btn->callback(preset5_cb, this);
        preset5Btn->color(FL_DARK3);
        preset5Btn->labelcolor(FL_WHITE);
        
        preset10Btn = new Fl_Button(310, 310, 80, 30, "10 Min");
        preset10Btn->callback(preset10_cb, this);
        preset10Btn->color(FL_DARK3);
        preset10Btn->labelcolor(FL_WHITE);
        
        preset30Btn = new Fl_Button(400, 310, 80, 30, "30 Min");
        preset30Btn->callback(preset30_cb, this);
        preset30Btn->color(FL_DARK3);
        preset30Btn->labelcolor(FL_WHITE);
        
        // Control buttons
        startBtn = new Fl_Button(50, 370, 150, 60, "▶ START");
        startBtn->callback(start_cb, this);
        startBtn->color(FL_DARK_GREEN);
        startBtn->labelsize(16);
        startBtn->labelfont(FL_BOLD);
        startBtn->labelcolor(FL_WHITE);
        
        pauseBtn = new Fl_Button(225, 370, 150, 60, "⏸ PAUSE");
        pauseBtn->callback(pause_cb, this);
        pauseBtn->color(fl_rgb_color(255, 152, 0));
        pauseBtn->labelsize(16);
        pauseBtn->labelfont(FL_BOLD);
        pauseBtn->labelcolor(FL_WHITE);
        pauseBtn->deactivate();
        
        resetBtn = new Fl_Button(400, 370, 150, 60, "⟳ RESET");
        resetBtn->callback(reset_cb, this);
        resetBtn->color(FL_BLUE);
        resetBtn->labelsize(16);
        resetBtn->labelfont(FL_BOLD);
        resetBtn->labelcolor(FL_WHITE);
        
        // Status label
        statusLabel = new Fl_Box(200, 450, 200, 30, "Ready to start");
        statusLabel->labelsize(14);
        statusLabel->labelcolor(fl_rgb_color(170, 170, 170));
        
        end();
        
        // Start update timer (10 times per second)
        Fl::add_timeout(0.1, timer_cb, this);
    }
    
private:
    static void timer_cb(void* userdata) {
        CountdownTimer* timer = (CountdownTimer*)userdata;
        timer->updateTimer();
        Fl::repeat_timeout(0.1, timer_cb, userdata);
    }
    
    void updateTimer() {
        if (running && !paused) {
            auto now = std::chrono::steady_clock::now();
            auto remaining = std::chrono::duration_cast<std::chrono::seconds>(
                endTime - now
            ).count();
            
            if (remaining <= 0) {
                remainingSeconds = 0;
                running = false;
                updateDisplay();
                timerComplete();
            } else {
                remainingSeconds = remaining;
                updateDisplay();
            }
        }
    }
    
    void updateDisplay() {
        int hours = remainingSeconds / 3600;
        int minutes = (remainingSeconds % 3600) / 60;
        int seconds = remainingSeconds % 60;
        
        std::ostringstream oss;
        oss << std::setfill('0') << std::setw(2) << hours << ":"
            << std::setfill('0') << std::setw(2) << minutes << ":"
            << std::setfill('0') << std::setw(2) << seconds;
        
        displayLabel->copy_label(oss.str().c_str());
        
        // Blink when paused
        if (paused && running) {
            static int blink = 0;
            blink++;
            if (blink % 5 == 0) {
                displayLabel->labelcolor(displayLabel->labelcolor() == FL_GREEN ? 
                                        fl_rgb_color(100, 100, 100) : FL_GREEN);
            }
        } else {
            displayLabel->labelcolor(FL_GREEN);
        }
    }
    
    static void start_cb(Fl_Widget* w, void* userdata) {
        CountdownTimer* timer = (CountdownTimer*)userdata;
        timer->startTimer();
    }
    
    static void pause_cb(Fl_Widget* w, void* userdata) {
        CountdownTimer* timer = (CountdownTimer*)userdata;
        timer->pauseTimer();
    }
    
    static void reset_cb(Fl_Widget* w, void* userdata) {
        CountdownTimer* timer = (CountdownTimer*)userdata;
        timer->resetTimer();
    }
    
    static void preset1_cb(Fl_Widget* w, void* userdata) {
        CountdownTimer* timer = (CountdownTimer*)userdata;
        timer->setPreset(0, 1, 0);
    }
    
    static void preset5_cb(Fl_Widget* w, void* userdata) {
        CountdownTimer* timer = (CountdownTimer*)userdata;
        timer->setPreset(0, 5, 0);
    }
    
    static void preset10_cb(Fl_Widget* w, void* userdata) {
        CountdownTimer* timer = (CountdownTimer*)userdata;
        timer->setPreset(0, 10, 0);
    }
    
    static void preset30_cb(Fl_Widget* w, void* userdata) {
        CountdownTimer* timer = (CountdownTimer*)userdata;
        timer->setPreset(0, 30, 0);
    }
    
    void setPreset(int h, int m, int s) {
        if (!running) {
            std::ostringstream h_oss, m_oss, s_oss;
            h_oss << h;
            m_oss << m;
            s_oss << s;
            
            hoursInput->value(h_oss.str().c_str());
            minutesInput->value(m_oss.str().c_str());
            secondsInput->value(s_oss.str().c_str());
            
            statusLabel->copy_label(("Preset: " + std::to_string(m) + " minute(s)").c_str());
        }
    }
    
    void startTimer() {
        if (running) return;
        
        int hours = atoi(hoursInput->value());
        int minutes = atoi(minutesInput->value());
        int seconds = atoi(secondsInput->value());
        
        int totalSeconds = hours * 3600 + minutes * 60 + seconds;
        
        if (totalSeconds <= 0) {
            fl_alert("Please set a valid time!");
            return;
        }
        
        remainingSeconds = totalSeconds;
        endTime = std::chrono::steady_clock::now() + std::chrono::seconds(totalSeconds);
        running = true;
        paused = false;
        
        startBtn->deactivate();
        pauseBtn->activate();
        pauseBtn->label("⏸ PAUSE");
        hoursInput->deactivate();
        minutesInput->deactivate();
        secondsInput->deactivate();
        
        statusLabel->copy_label("Timer running...");
        statusLabel->labelcolor(FL_GREEN);
        
        updateDisplay();
    }
    
    void pauseTimer() {
        if (!running) return;
        
        paused = !paused;
        
        if (paused) {
            pauseBtn->label("▶ RESUME");
            statusLabel->copy_label("Timer paused");
            statusLabel->labelcolor(fl_rgb_color(255, 152, 0));
        } else {
            endTime = std::chrono::steady_clock::now() + 
                     std::chrono::seconds(remainingSeconds);
            pauseBtn->label("⏸ PAUSE");
            statusLabel->copy_label("Timer running...");
            statusLabel->labelcolor(FL_GREEN);
        }
    }
    
    void resetTimer() {
        running = false;
        paused = false;
        remainingSeconds = 0;
        
        displayLabel->copy_label("00:00:00");
        displayLabel->labelcolor(FL_GREEN);
        
        startBtn->activate();
        pauseBtn->deactivate();
        pauseBtn->label("⏸ PAUSE");
        hoursInput->activate();
        minutesInput->activate();
        secondsInput->activate();
        
        hoursInput->value("0");
        minutesInput->value("0");
        secondsInput->value("0");
        
        statusLabel->copy_label("Timer reset");
        statusLabel->labelcolor(fl_rgb_color(170, 170, 170));
    }
    
    void timerComplete() {
        startBtn->activate();
        pauseBtn->deactivate();
        hoursInput->activate();
        minutesInput->activate();
        secondsInput->activate();
        
        statusLabel->copy_label("Time's Up! 🎉");
        statusLabel->labelcolor(fl_rgb_color(255, 82, 82));
        
        fl_beep();
        fl_message("⏰ Timer Complete\n\nTime's Up!\n\nYour countdown has finished.");
        
        statusLabel->copy_label("Ready to start");
        statusLabel->labelcolor(fl_rgb_color(170, 170, 170));
    }
};

int main(int argc, char **argv) {
    Fl::scheme("gtk+");
    CountdownTimer window;
    window.show(argc, argv);
    return Fl::run();
}
