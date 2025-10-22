# Telugu Image Translator

This project is a Flask web application that allows users to upload images containing Telugu text and translates the extracted text into English. It utilizes Optical Character Recognition (OCR) to detect text in images and the Google Translate API for translation.

## Project Structure

```
telugu-image-translator
├── app.py                     # Main entry point for the Flask application
├── translator
│   ├── __init__.py           # Initializes the translator package
│   ├── ocr.py                # Functions for Optical Character Recognition
│   └── translate.py           # Functions for translating text
├── templates
│   ├── base.html             # Base HTML template
│   └── index.html            # Main HTML page for image upload and translation
├── static
│   ├── css
│   │   └── styles.css        # CSS styles for the web application
│   └── js
│       └── main.js           # JavaScript for client-side functionality
├── uploads                    # Directory for temporarily storing uploaded images
├── tests
│   └── test_app.py           # Unit tests for the application
├── requirements.txt           # Python dependencies for the project
├── Dockerfile                 # Instructions for building a Docker image
├── docker-compose.yml         # Defines and runs multi-container Docker applications
├── Procfile                   # Command to run the application for deployment
├── .gitignore                 # Files and directories to ignore by Git
└── README.md                  # Documentation for the project
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd telugu-image-translator
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up the environment variables if necessary (e.g., for Google Translate API).

## Usage

1. Run the application:
   ```
   python app.py
   ```

2. Open your web browser and navigate to `http://127.0.0.1:5000`.

3. Upload an image containing Telugu text and click the translate button to see the translated text.

## Testing

To run the tests, use:
```
pytest tests/test_app.py
```

## Docker

To build and run the application using Docker, use:
```
docker-compose up --build
```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.