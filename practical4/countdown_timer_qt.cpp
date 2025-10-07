#include <QApplication>
#include <QWidget>
#include <QVBoxLayout>
#include <QHBoxLayout>
#include <QLabel>
#include <QSpinBox>
#include <QPushButton>
#include <QLCDNumber>
#include <QTimer>
#include <QMessageBox>
#include <QFont>

class CountdownTimer : public QWidget {
    Q_OBJECT

private:
    QSpinBox *hoursSpinBox;
    QSpinBox *minutesSpinBox;
    QSpinBox *secondsSpinBox;
    QLCDNumber *hoursDisplay;
    QLCDNumber *minutesDisplay;
    QLCDNumber *secondsDisplay;
    QPushButton *startButton;
    QPushButton *pauseButton;
    QPushButton *resetButton;
    QTimer *timer;
    
    int totalSeconds;
    int remainingSeconds;
    bool isRunning;

public:
    CountdownTimer(QWidget *parent = nullptr) : QWidget(parent) {
        isRunning = false;
        totalSeconds = 0;
        remainingSeconds = 0;
        
        setupUI();
        
        timer = new QTimer(this);
        connect(timer, &QTimer::timeout, this, &CountdownTimer::updateTimer);
    }

private:
    void setupUI() {
        setWindowTitle("Countdown Timer");
        setMinimumSize(600, 400);
        setStyleSheet("QWidget { background-color: #2b2b2b; color: #ffffff; }");
        
        QVBoxLayout *mainLayout = new QVBoxLayout(this);
        mainLayout->setSpacing(20);
        mainLayout->setContentsMargins(30, 30, 30, 30);
        
        // Title
        QLabel *titleLabel = new QLabel("⏱️ Countdown Timer");
        QFont titleFont("Arial", 24, QFont::Bold);
        titleLabel->setFont(titleFont);
        titleLabel->setAlignment(Qt::AlignCenter);
        titleLabel->setStyleSheet("color: #4CAF50; margin-bottom: 20px;");
        mainLayout->addWidget(titleLabel);
        
        // Time Display
        QHBoxLayout *displayLayout = new QHBoxLayout();
        displayLayout->setSpacing(10);
        
        hoursDisplay = createLCDDisplay();
        minutesDisplay = createLCDDisplay();
        secondsDisplay = createLCDDisplay();
        
        QLabel *colonLabel1 = createColonLabel();
        QLabel *colonLabel2 = createColonLabel();
        
        displayLayout->addStretch();
        displayLayout->addWidget(hoursDisplay);
        displayLayout->addWidget(colonLabel1);
        displayLayout->addWidget(minutesDisplay);
        displayLayout->addWidget(colonLabel2);
        displayLayout->addWidget(secondsDisplay);
        displayLayout->addStretch();
        
        mainLayout->addLayout(displayLayout);
        
        // Labels
        QHBoxLayout *labelLayout = new QHBoxLayout();
        QLabel *hoursLabel = createLabel("Hours");
        QLabel *minutesLabel = createLabel("Minutes");
        QLabel *secondsLabel = createLabel("Seconds");
        
        labelLayout->addStretch();
        labelLayout->addWidget(hoursLabel);
        labelLayout->addWidget(minutesLabel);
        labelLayout->addWidget(secondsLabel);
        labelLayout->addStretch();
        
        mainLayout->addLayout(labelLayout);
        
        // Input Controls
        QHBoxLayout *inputLayout = new QHBoxLayout();
        inputLayout->setSpacing(20);
        
        hoursSpinBox = createSpinBox(23);
        minutesSpinBox = createSpinBox(59);
        secondsSpinBox = createSpinBox(59);
        
        inputLayout->addStretch();
        inputLayout->addWidget(hoursSpinBox);
        inputLayout->addWidget(minutesSpinBox);
        inputLayout->addWidget(secondsSpinBox);
        inputLayout->addStretch();
        
        mainLayout->addLayout(inputLayout);
        
        mainLayout->addSpacing(20);
        
        // Buttons
        QHBoxLayout *buttonLayout = new QHBoxLayout();
        buttonLayout->setSpacing(15);
        
        startButton = createButton("▶ Start", "#4CAF50");
        pauseButton = createButton("⏸ Pause", "#FF9800");
        resetButton = createButton("⟲ Reset", "#f44336");
        
        pauseButton->setEnabled(false);
        
        connect(startButton, &QPushButton::clicked, this, &CountdownTimer::startTimer);
        connect(pauseButton, &QPushButton::clicked, this, &CountdownTimer::pauseTimer);
        connect(resetButton, &QPushButton::clicked, this, &CountdownTimer::resetTimer);
        
        buttonLayout->addStretch();
        buttonLayout->addWidget(startButton);
        buttonLayout->addWidget(pauseButton);
        buttonLayout->addWidget(resetButton);
        buttonLayout->addStretch();
        
        mainLayout->addLayout(buttonLayout);
        mainLayout->addStretch();
    }
    
    QLCDNumber* createLCDDisplay() {
        QLCDNumber *lcd = new QLCDNumber(2);
        lcd->setSegmentStyle(QLCDNumber::Flat);
        lcd->setMinimumSize(100, 80);
        lcd->setStyleSheet(
            "QLCDNumber {"
            "   background-color: #1a1a1a;"
            "   color: #00ff00;"
            "   border: 2px solid #4CAF50;"
            "   border-radius: 10px;"
            "}"
        );
        lcd->display(0);
        return lcd;
    }
    
    QLabel* createColonLabel() {
        QLabel *label = new QLabel(":");
        QFont font("Arial", 48, QFont::Bold);
        label->setFont(font);
        label->setStyleSheet("color: #4CAF50; margin: 0 10px;");
        label->setAlignment(Qt::AlignCenter);
        return label;
    }
    
    QLabel* createLabel(const QString &text) {
        QLabel *label = new QLabel(text);
        QFont font("Arial", 12);
        label->setFont(font);
        label->setStyleSheet("color: #9E9E9E; margin: 0 30px;");
        label->setAlignment(Qt::AlignCenter);
        return label;
    }
    
    QSpinBox* createSpinBox(int max) {
        QSpinBox *spinBox = new QSpinBox();
        spinBox->setMinimum(0);
        spinBox->setMaximum(max);
        spinBox->setValue(0);
        spinBox->setMinimumWidth(80);
        spinBox->setStyleSheet(
            "QSpinBox {"
            "   background-color: #3a3a3a;"
            "   color: #ffffff;"
            "   border: 2px solid #555555;"
            "   border-radius: 5px;"
            "   padding: 8px;"
            "   font-size: 16px;"
            "}"
            "QSpinBox::up-button, QSpinBox::down-button {"
            "   background-color: #4CAF50;"
            "   border-radius: 3px;"
            "   width: 20px;"
            "}"
            "QSpinBox::up-button:hover, QSpinBox::down-button:hover {"
            "   background-color: #66BB6A;"
            "}"
        );
        return spinBox;
    }
    
    QPushButton* createButton(const QString &text, const QString &color) {
        QPushButton *button = new QPushButton(text);
        button->setMinimumSize(120, 45);
        QFont font("Arial", 12, QFont::Bold);
        button->setFont(font);
        button->setCursor(Qt::PointingHandCursor);
        button->setStyleSheet(QString(
            "QPushButton {"
            "   background-color: %1;"
            "   color: white;"
            "   border: none;"
            "   border-radius: 8px;"
            "   padding: 10px 20px;"
            "}"
            "QPushButton:hover {"
            "   background-color: %2;"
            "}"
            "QPushButton:pressed {"
            "   background-color: %3;"
            "}"
            "QPushButton:disabled {"
            "   background-color: #555555;"
            "   color: #888888;"
            "}"
        ).arg(color)
         .arg(lightenColor(color, 20))
         .arg(darkenColor(color, 20)));
        return button;
    }
    
    QString lightenColor(const QString &color, int amount) {
        QColor c(color);
        return c.lighter(100 + amount).name();
    }
    
    QString darkenColor(const QString &color, int amount) {
        QColor c(color);
        return c.darker(100 + amount).name();
    }

private slots:
    void startTimer() {
        if (!isRunning) {
            int hours = hoursSpinBox->value();
            int minutes = minutesSpinBox->value();
            int seconds = secondsSpinBox->value();
            
            totalSeconds = hours * 3600 + minutes * 60 + seconds;
            
            if (totalSeconds == 0) {
                QMessageBox::warning(this, "Invalid Time", 
                    "Please set a time greater than 0!");
                return;
            }
            
            remainingSeconds = totalSeconds;
            isRunning = true;
            
            timer->start(1000);
            
            startButton->setEnabled(false);
            pauseButton->setEnabled(true);
            hoursSpinBox->setEnabled(false);
            minutesSpinBox->setEnabled(false);
            secondsSpinBox->setEnabled(false);
            
            updateDisplay();
        }
    }
    
    void pauseTimer() {
        if (isRunning) {
            timer->stop();
            isRunning = false;
            startButton->setText("▶ Resume");
            startButton->setEnabled(true);
            pauseButton->setEnabled(false);
        }
    }
    
    void resetTimer() {
        timer->stop();
        isRunning = false;
        remainingSeconds = 0;
        
        hoursDisplay->display(0);
        minutesDisplay->display(0);
        secondsDisplay->display(0);
        
        hoursSpinBox->setValue(0);
        minutesSpinBox->setValue(0);
        secondsSpinBox->setValue(0);
        
        startButton->setText("▶ Start");
        startButton->setEnabled(true);
        pauseButton->setEnabled(false);
        hoursSpinBox->setEnabled(true);
        minutesSpinBox->setEnabled(true);
        secondsSpinBox->setEnabled(true);
    }
    
    void updateTimer() {
        if (remainingSeconds > 0) {
            remainingSeconds--;
            updateDisplay();
        } else {
            timer->stop();
            isRunning = false;
            
            QMessageBox::information(this, "Time's Up!", 
                "⏰ The countdown timer has finished!");
            
            resetTimer();
        }
    }
    
    void updateDisplay() {
        int hours = remainingSeconds / 3600;
        int minutes = (remainingSeconds % 3600) / 60;
        int seconds = remainingSeconds % 60;
        
        hoursDisplay->display(hours);
        minutesDisplay->display(minutes);
        secondsDisplay->display(seconds);
    }
};

int main(int argc, char *argv[]) {
    QApplication app(argc, argv);
    
    CountdownTimer timer;
    timer.show();
    
    return app.exec();
}

#include "countdown_timer_qt.moc"
