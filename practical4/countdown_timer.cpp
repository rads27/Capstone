#include <gtk/gtk.h>
#include <iostream>
#include <string>

class CountdownTimer {
private:
    GtkWidget *window;
    GtkWidget *label;
    GtkWidget *entry_hours;
    GtkWidget *entry_minutes;
    GtkWidget *entry_seconds;
    GtkWidget *start_button;
    GtkWidget *stop_button;
    GtkWidget *reset_button;
    
    int total_seconds;
    int remaining_seconds;
    guint timer_id;
    bool is_running;

public:
    CountdownTimer() : total_seconds(0), remaining_seconds(0), timer_id(0), is_running(false) {}
    
    void create_window() {
        // Create main window
        window = gtk_window_new(GTK_WINDOW_TOPLEVEL);
        gtk_window_set_title(GTK_WINDOW(window), "⏱️ Countdown Timer");
        gtk_window_set_default_size(GTK_WINDOW(window), 500, 400);
        gtk_window_set_position(GTK_WINDOW(window), GTK_WIN_POS_CENTER);
        gtk_container_set_border_width(GTK_CONTAINER(window), 20);
        
        // Connect close event
        g_signal_connect(window, "destroy", G_CALLBACK(gtk_main_quit), NULL);
        
        // Main vertical box
        GtkWidget *vbox = gtk_box_new(GTK_ORIENTATION_VERTICAL, 15);
        gtk_container_add(GTK_CONTAINER(window), vbox);
        
        // Title label
        GtkWidget *title = gtk_label_new(NULL);
        gtk_label_set_markup(GTK_LABEL(title), "<span font='24' weight='bold'>Countdown Timer</span>");
        gtk_box_pack_start(GTK_BOX(vbox), title, FALSE, FALSE, 10);
        
        // Timer display label
        label = gtk_label_new(NULL);
        gtk_label_set_markup(GTK_LABEL(label), "<span font='48' weight='bold' foreground='#0e639c'>00:00:00</span>");
        gtk_box_pack_start(GTK_BOX(vbox), label, TRUE, TRUE, 20);
        
        // Input section
        GtkWidget *input_frame = gtk_frame_new("Set Timer");
        gtk_box_pack_start(GTK_BOX(vbox), input_frame, FALSE, FALSE, 10);
        
        GtkWidget *input_grid = gtk_grid_new();
        gtk_grid_set_row_spacing(GTK_GRID(input_grid), 10);
        gtk_grid_set_column_spacing(GTK_GRID(input_grid), 10);
        gtk_container_set_border_width(GTK_CONTAINER(input_grid), 15);
        gtk_container_add(GTK_CONTAINER(input_frame), input_grid);
        
        // Hours
        GtkWidget *hours_label = gtk_label_new("Hours:");
        gtk_grid_attach(GTK_GRID(input_grid), hours_label, 0, 0, 1, 1);
        entry_hours = gtk_entry_new();
        gtk_entry_set_text(GTK_ENTRY(entry_hours), "0");
        gtk_entry_set_width_chars(GTK_ENTRY(entry_hours), 5);
        gtk_grid_attach(GTK_GRID(input_grid), entry_hours, 1, 0, 1, 1);
        
        // Minutes
        GtkWidget *minutes_label = gtk_label_new("Minutes:");
        gtk_grid_attach(GTK_GRID(input_grid), minutes_label, 2, 0, 1, 1);
        entry_minutes = gtk_entry_new();
        gtk_entry_set_text(GTK_ENTRY(entry_minutes), "0");
        gtk_entry_set_width_chars(GTK_ENTRY(entry_minutes), 5);
        gtk_grid_attach(GTK_GRID(input_grid), entry_minutes, 3, 0, 1, 1);
        
        // Seconds
        GtkWidget *seconds_label = gtk_label_new("Seconds:");
        gtk_grid_attach(GTK_GRID(input_grid), seconds_label, 4, 0, 1, 1);
        entry_seconds = gtk_entry_new();
        gtk_entry_set_text(GTK_ENTRY(entry_seconds), "0");
        gtk_entry_set_width_chars(GTK_ENTRY(entry_seconds), 5);
        gtk_grid_attach(GTK_GRID(input_grid), entry_seconds, 5, 0, 1, 1);
        
        // Buttons
        GtkWidget *button_box = gtk_box_new(GTK_ORIENTATION_HORIZONTAL, 10);
        gtk_box_set_homogeneous(GTK_BOX(button_box), TRUE);
        gtk_box_pack_start(GTK_BOX(vbox), button_box, FALSE, FALSE, 10);
        
        // Start button
        start_button = gtk_button_new_with_label("▶ Start");
        g_signal_connect(start_button, "clicked", G_CALLBACK(on_start_clicked_static), this);
        gtk_box_pack_start(GTK_BOX(button_box), start_button, TRUE, TRUE, 0);
        
        // Stop button
        stop_button = gtk_button_new_with_label("⏸ Pause");
        g_signal_connect(stop_button, "clicked", G_CALLBACK(on_stop_clicked_static), this);
        gtk_widget_set_sensitive(stop_button, FALSE);
        gtk_box_pack_start(GTK_BOX(button_box), stop_button, TRUE, TRUE, 0);
        
        // Reset button
        reset_button = gtk_button_new_with_label("↻ Reset");
        g_signal_connect(reset_button, "clicked", G_CALLBACK(on_reset_clicked_static), this);
        gtk_box_pack_start(GTK_BOX(button_box), reset_button, TRUE, TRUE, 0);
        
        // Preset buttons
        GtkWidget *preset_label = gtk_label_new("Quick Presets:");
        gtk_box_pack_start(GTK_BOX(vbox), preset_label, FALSE, FALSE, 0);
        
        GtkWidget *preset_box = gtk_box_new(GTK_ORIENTATION_HORIZONTAL, 10);
        gtk_box_set_homogeneous(GTK_BOX(preset_box), TRUE);
        gtk_box_pack_start(GTK_BOX(vbox), preset_box, FALSE, FALSE, 0);
        
        GtkWidget *preset_1min = gtk_button_new_with_label("1 Min");
        g_signal_connect(preset_1min, "clicked", G_CALLBACK(on_preset_clicked_static), this);
        g_object_set_data(G_OBJECT(preset_1min), "seconds", GINT_TO_POINTER(60));
        gtk_box_pack_start(GTK_BOX(preset_box), preset_1min, TRUE, TRUE, 0);
        
        GtkWidget *preset_5min = gtk_button_new_with_label("5 Min");
        g_signal_connect(preset_5min, "clicked", G_CALLBACK(on_preset_clicked_static), this);
        g_object_set_data(G_OBJECT(preset_5min), "seconds", GINT_TO_POINTER(300));
        gtk_box_pack_start(GTK_BOX(preset_box), preset_5min, TRUE, TRUE, 0);
        
        GtkWidget *preset_10min = gtk_button_new_with_label("10 Min");
        g_signal_connect(preset_10min, "clicked", G_CALLBACK(on_preset_clicked_static), this);
        g_object_set_data(G_OBJECT(preset_10min), "seconds", GINT_TO_POINTER(600));
        gtk_box_pack_start(GTK_BOX(preset_box), preset_10min, TRUE, TRUE, 0);
        
        GtkWidget *preset_30min = gtk_button_new_with_label("30 Min");
        g_signal_connect(preset_30min, "clicked", G_CALLBACK(on_preset_clicked_static), this);
        g_object_set_data(G_OBJECT(preset_30min), "seconds", GINT_TO_POINTER(1800));
        gtk_box_pack_start(GTK_BOX(preset_box), preset_30min, TRUE, TRUE, 0);
        
        gtk_widget_show_all(window);
    }
    
    void update_display() {
        int hours = remaining_seconds / 3600;
        int minutes = (remaining_seconds % 3600) / 60;
        int seconds = remaining_seconds % 60;
        
        char time_str[100];
        snprintf(time_str, sizeof(time_str), 
                "<span font='48' weight='bold' foreground='#0e639c'>%02d:%02d:%02d</span>",
                hours, minutes, seconds);
        
        gtk_label_set_markup(GTK_LABEL(label), time_str);
    }
    
    static gboolean timer_callback_static(gpointer data) {
        CountdownTimer* timer = static_cast<CountdownTimer*>(data);
        return timer->timer_callback();
    }
    
    gboolean timer_callback() {
        if (remaining_seconds > 0) {
            remaining_seconds--;
            update_display();
            return TRUE;  // Continue timer
        } else {
            // Timer finished
            is_running = false;
            gtk_widget_set_sensitive(start_button, TRUE);
            gtk_widget_set_sensitive(stop_button, FALSE);
            
            // Show notification
            gtk_label_set_markup(GTK_LABEL(label), 
                "<span font='48' weight='bold' foreground='#4ec9b0'>00:00:00</span>");
            
            GtkWidget *dialog = gtk_message_dialog_new(GTK_WINDOW(window),
                                                       GTK_DIALOG_DESTROY_WITH_PARENT,
                                                       GTK_MESSAGE_INFO,
                                                       GTK_BUTTONS_OK,
                                                       "⏰ Time's Up!");
            gtk_message_dialog_format_secondary_text(GTK_MESSAGE_DIALOG(dialog),
                                                     "Your countdown timer has finished!");
            gtk_dialog_run(GTK_DIALOG(dialog));
            gtk_widget_destroy(dialog);
            
            return FALSE;  // Stop timer
        }
    }
    
    static void on_start_clicked_static(GtkWidget *widget, gpointer data) {
        CountdownTimer* timer = static_cast<CountdownTimer*>(data);
        timer->on_start_clicked();
    }
    
    void on_start_clicked() {
        if (!is_running) {
            // Get time from entries
            const char *hours_text = gtk_entry_get_text(GTK_ENTRY(entry_hours));
            const char *minutes_text = gtk_entry_get_text(GTK_ENTRY(entry_minutes));
            const char *seconds_text = gtk_entry_get_text(GTK_ENTRY(entry_seconds));
            
            int hours = atoi(hours_text);
            int minutes = atoi(minutes_text);
            int seconds = atoi(seconds_text);
            
            total_seconds = hours * 3600 + minutes * 60 + seconds;
            
            if (total_seconds <= 0) {
                GtkWidget *dialog = gtk_message_dialog_new(GTK_WINDOW(window),
                                                           GTK_DIALOG_DESTROY_WITH_PARENT,
                                                           GTK_MESSAGE_WARNING,
                                                           GTK_BUTTONS_OK,
                                                           "Invalid Time");
                gtk_message_dialog_format_secondary_text(GTK_MESSAGE_DIALOG(dialog),
                                                         "Please enter a valid time greater than 0.");
                gtk_dialog_run(GTK_DIALOG(dialog));
                gtk_widget_destroy(dialog);
                return;
            }
            
            remaining_seconds = total_seconds;
            is_running = true;
            
            // Start timer (1000ms = 1 second)
            timer_id = g_timeout_add(1000, timer_callback_static, this);
            
            // Update UI
            gtk_widget_set_sensitive(start_button, FALSE);
            gtk_widget_set_sensitive(stop_button, TRUE);
            gtk_widget_set_sensitive(entry_hours, FALSE);
            gtk_widget_set_sensitive(entry_minutes, FALSE);
            gtk_widget_set_sensitive(entry_seconds, FALSE);
            
            update_display();
        }
    }
    
    static void on_stop_clicked_static(GtkWidget *widget, gpointer data) {
        CountdownTimer* timer = static_cast<CountdownTimer*>(data);
        timer->on_stop_clicked();
    }
    
    void on_stop_clicked() {
        if (is_running) {
            // Stop timer
            g_source_remove(timer_id);
            is_running = false;
            
            // Update UI
            gtk_widget_set_sensitive(start_button, TRUE);
            gtk_widget_set_sensitive(stop_button, FALSE);
        }
    }
    
    static void on_reset_clicked_static(GtkWidget *widget, gpointer data) {
        CountdownTimer* timer = static_cast<CountdownTimer*>(data);
        timer->on_reset_clicked();
    }
    
    void on_reset_clicked() {
        // Stop timer if running
        if (is_running) {
            g_source_remove(timer_id);
            is_running = false;
        }
        
        // Reset values
        remaining_seconds = 0;
        total_seconds = 0;
        
        // Reset display
        gtk_label_set_markup(GTK_LABEL(label), 
            "<span font='48' weight='bold' foreground='#0e639c'>00:00:00</span>");
        
        // Reset entries
        gtk_entry_set_text(GTK_ENTRY(entry_hours), "0");
        gtk_entry_set_text(GTK_ENTRY(entry_minutes), "0");
        gtk_entry_set_text(GTK_ENTRY(entry_seconds), "0");
        
        // Update UI
        gtk_widget_set_sensitive(start_button, TRUE);
        gtk_widget_set_sensitive(stop_button, FALSE);
        gtk_widget_set_sensitive(entry_hours, TRUE);
        gtk_widget_set_sensitive(entry_minutes, TRUE);
        gtk_widget_set_sensitive(entry_seconds, TRUE);
    }
    
    static void on_preset_clicked_static(GtkWidget *widget, gpointer data) {
        CountdownTimer* timer = static_cast<CountdownTimer*>(data);
        int seconds = GPOINTER_TO_INT(g_object_get_data(G_OBJECT(widget), "seconds"));
        timer->set_preset(seconds);
    }
    
    void set_preset(int seconds) {
        int hours = seconds / 3600;
        int minutes = (seconds % 3600) / 60;
        int secs = seconds % 60;
        
        char buffer[10];
        snprintf(buffer, sizeof(buffer), "%d", hours);
        gtk_entry_set_text(GTK_ENTRY(entry_hours), buffer);
        
        snprintf(buffer, sizeof(buffer), "%d", minutes);
        gtk_entry_set_text(GTK_ENTRY(entry_minutes), buffer);
        
        snprintf(buffer, sizeof(buffer), "%d", secs);
        gtk_entry_set_text(GTK_ENTRY(entry_seconds), buffer);
    }
};

int main(int argc, char *argv[]) {
    gtk_init(&argc, &argv);
    
    CountdownTimer timer;
    timer.create_window();
    
    gtk_main();
    
    return 0;
}
