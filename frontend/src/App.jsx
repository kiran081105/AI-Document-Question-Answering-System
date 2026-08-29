import { useEffect, useRef, useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const fileInputRef = useRef(null);

  const [documents, setDocuments] = useState([]);
  const [loadingDocuments, setLoadingDocuments] = useState(true);

  const [uploading, setUploading] = useState(false);
  const [deletingDocumentId, setDeletingDocumentId] = useState(null);

  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const [selectedDocumentId, setSelectedDocumentId] =
    useState("");

  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState([]);

  const [asking, setAsking] = useState(false);

  // =================================
  // LOAD DOCUMENTS
  // =================================

  const loadDocuments = async () => {
    setLoadingDocuments(true);

    try {
      const response = await fetch(
        `${API_URL}/documents`
      );

      if (!response.ok) {
        throw new Error("Failed to load documents.");
      }

      const data = await response.json();

      setDocuments(data);

    } catch (err) {
      console.error(err);
      setError("Unable to load documents.");

    } finally {
      setLoadingDocuments(false);
    }
  };

  // =================================
  // LOAD DOCUMENTS ON START
  // =================================

  useEffect(() => {
    loadDocuments();
  }, []);

  // =================================
  // OPEN FILE PICKER
  // =================================

  const handleUploadClick = () => {
    fileInputRef.current.click();
  };

  // =================================
  // FILE SELECTED
  // =================================

  const handleFileChange = async (event) => {
    const file = event.target.files[0];

    if (!file) {
      return;
    }

    setMessage("");
    setError("");

    if (
      !file.name
        .toLowerCase()
        .endsWith(".pdf")
    ) {
      setError("Only PDF files are allowed.");
      return;
    }

    await uploadDocument(file);

    event.target.value = "";
  };

  // =================================
  // UPLOAD DOCUMENT
  // =================================

  const uploadDocument = async (file) => {
    setUploading(true);

    setMessage("");
    setError("");

    const formData = new FormData();

    formData.append("file", file);

    try {
      const response = await fetch(
        `${API_URL}/upload`,
        {
          method: "POST",
          body: formData,
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Upload failed."
        );
      }

      setMessage(
        `${data.original_name} uploaded successfully.`
      );

      await loadDocuments();

    } catch (err) {
      console.error(err);

      setError(
        err.message ||
        "Something went wrong while uploading."
      );

    } finally {
      setUploading(false);
    }
  };

  // =================================
  // DELETE DOCUMENT
  // =================================

  const deleteDocument = async (
    documentId,
    filename
  ) => {

    const confirmed = window.confirm(
      `Are you sure you want to delete "${filename}"?`
    );

    if (!confirmed) {
      return;
    }

    setDeletingDocumentId(documentId);
    setError("");
    setMessage("");

    try {

      const response = await fetch(
        `${API_URL}/documents/${documentId}`,
        {
          method: "DELETE",
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail ||
          "Failed to delete document."
        );
      }

      // Remove deleted document from UI
      setDocuments((currentDocuments) =>
        currentDocuments.filter(
          (document) =>
            Number(document.document_id) !==
            Number(documentId)
        )
      );

      // Clear selected document
      if (
        Number(selectedDocumentId) ===
        Number(documentId)
      ) {

        setSelectedDocumentId("");
        setAnswer("");
        setSources([]);
      }

      setMessage(
        `${filename} deleted successfully.`
      );

    } catch (err) {

      console.error(err);

      setError(
        err.message ||
        "Failed to delete document."
      );

    } finally {

      setDeletingDocumentId(null);

    }
  };

  // =================================
  // ASK QUESTION
  // =================================

  const askQuestion = async () => {

    const trimmedQuestion =
      question.trim();

    if (!trimmedQuestion) {
      setError("Please enter a question.");
      return;
    }

    setAsking(true);

    setError("");
    setAnswer("");
    setSources([]);

    try {

      const response = await fetch(
        `${API_URL}/ask`,
        {
          method: "POST",

          headers: {
            "Content-Type":
              "application/json",
          },

          body: JSON.stringify({
            question: trimmedQuestion,

            document_id:
              selectedDocumentId === ""
                ? null
                : Number(selectedDocumentId),
          }),
        }
      );

      const data =
        await response.json();

      if (!response.ok) {

        throw new Error(
          data.detail ||
          "Failed to get an answer."
        );

      }

      console.log(
        "Ask response:",
        data
      );

      setAnswer(
        data.answer ||
        "No answer returned."
      );

      setSources(
        data.sources || []
      );

    } catch (err) {

      console.error(err);

      setError(
        err.message ||
        "Something went wrong while asking the question."
      );

    } finally {

      setAsking(false);

    }
  };

  // =================================
  // ENTER KEY
  // =================================

  const handleQuestionKeyDown = (event) => {

    if (
      event.key === "Enter" &&
      !event.shiftKey
    ) {

      event.preventDefault();

      askQuestion();

    }
  };

  // =================================
  // FORMAT DATE
  // =================================

  const formatDate = (date) => {

    if (!date) {
      return "Unknown";
    }

    try {

      return new Date(date)
        .toLocaleDateString(
          "en-IN",
          {
            day: "2-digit",
            month: "short",
            year: "numeric",
          }
        );

    } catch {

      return date;

    }
  };

  // =================================
  // RENDER
  // =================================

  return (
    <div className="app">

      {/* HEADER */}

      <header className="header">

        <div>

          <h1>
            AI Document QA
          </h1>

          <p>
            Ask questions from your
            documents using AI
          </p>

        </div>

      </header>


      {/* MAIN */}

      <main className="main">


        {/* DOCUMENT PANEL */}

        <section className="documents-panel">

          <h2>
            Documents
          </h2>


          <input
            ref={fileInputRef}
            type="file"
            accept=".pdf,application/pdf"
            style={{
              display: "none"
            }}
            onChange={
              handleFileChange
            }
          />


          <button
            className="upload-button"
            onClick={
              handleUploadClick
            }
            disabled={uploading}
          >

            {uploading
              ? "Processing..."
              : "Upload PDF"
            }

          </button>


          {/* SUCCESS */}

          {message && (

            <div className="success-message">
              ✓ {message}
            </div>

          )}


          {/* ERROR */}

          {error && (

            <div className="error-message">
              ✕ {error}
            </div>

          )}


          {/* DOCUMENT LIST */}

          <div className="document-list">

            {loadingDocuments && (

              <div className="loading-message">
                Loading documents...
              </div>

            )}


            {!loadingDocuments &&
              documents.length === 0 && (

                <div className="empty-state">

                  <div className="empty-icon">
                    📄
                  </div>

                  <strong>
                    No documents yet
                  </strong>

                  <p>
                    Upload a PDF to
                    get started.
                  </p>

                </div>

              )
            }


            {!loadingDocuments &&
              documents.map((document) => (

                <div
                  className="document-card"
                  key={
                    document.document_id
                  }
                >

                  {/* PDF HEADER */}

                  <div className="document-top">

                    <div className="pdf-icon">
                      PDF
                    </div>

                    <div className="document-name">
                      {document.filename}
                    </div>

                  </div>


                  {/* DOCUMENT INFO */}

                  <div className="document-info">

                    {document.page_count}
                    {" pages · "}
                    {document.chunk_count}
                    {" chunks"}

                  </div>


                  {/* STATUS */}

                  <div className="document-bottom">

                    <span
                      className={
                        `status-badge ${
                          document.status
                            ?.toLowerCase()
                        }`
                      }
                    >
                      {document.status}
                    </span>

                    <span className="upload-date">

                      {formatDate(
                        document.upload_date
                      )}

                    </span>

                  </div>


                  {/* DELETE BUTTON */}

                  <button
                    className="delete-document-button"
                    onClick={() =>
                      deleteDocument(
                        document.document_id,
                        document.filename
                      )
                    }
                    disabled={
                      deletingDocumentId ===
                      document.document_id
                    }
                  >

                    {deletingDocumentId ===
                    document.document_id

                      ? "Deleting..."

                      : "🗑 Delete"

                    }

                  </button>

                </div>

              ))
            }

          </div>

        </section>


        {/* CHAT PANEL */}

        <section className="chat-panel">

          <h2>
            Ask Your Documents
          </h2>


          {/* DOCUMENT SELECTOR */}

          <div className="document-selector">

            <label>
              Search in
            </label>

            <select
              value={
                selectedDocumentId
              }
              onChange={(event) =>
                setSelectedDocumentId(
                  event.target.value
                )
              }
            >

              <option value="">
                All Documents
              </option>


              {documents.map(
                (document) => (

                  <option
                    key={
                      document.document_id
                    }
                    value={
                      document.document_id
                    }
                  >

                    {document.filename}

                  </option>

                )
              )}

            </select>

          </div>


          {/* QUESTION */}

          <div className="question-box">

            <input
              type="text"
              value={question}
              onChange={(event) =>
                setQuestion(
                  event.target.value
                )
              }
              onKeyDown={
                handleQuestionKeyDown
              }
              placeholder={
                "Ask a question about your documents..."
              }
              disabled={asking}
            />


            <button
              onClick={askQuestion}
              disabled={asking}
            >

              {asking
                ? "Thinking..."
                : "Ask"
              }

            </button>

          </div>


          {/* ANSWER */}

          <div className="answer-box">

            <h3>
              AI Answer
            </h3>


            {asking && (

              <div className="loading-answer">

                Searching documents and
                generating an answer...

              </div>

            )}


            {!asking && answer && (

              <div className="answer-text">

                {answer}

              </div>

            )}


            {!asking && !answer && (

              <p>
                Ask a question to get
                an AI-generated answer.
              </p>

            )}

          </div>


          {/* SOURCES */}

          <div className="sources-box">

            <h3>
              Sources
            </h3>


            {sources.length === 0 && (

              <p>
                Sources will appear here
                after you ask a question.
              </p>

            )}


            {sources.length > 0 && (

              <div className="sources-list">

                {sources.map(
                  (source, index) => (

                    <div
                      className="source-card"
                      key={index}
                    >

                      <div className="source-header">

                        <strong>

                          📄{" "}

                          {source.document
                            ?.filename ||
                            "Document"}

                        </strong>

                        <span>

                          Page{" "}

                          {source.document
                            ?.page_number}

                        </span>

                      </div>


                      <p>

                        {source.document
                          ?.text}

                      </p>


                      <small>

                        Chunk{" "}

                        {source.document
                          ?.chunk_index}

                        {" · "}

                        Distance{" "}

                        {typeof source.distance ===
                        "number"

                          ? source.distance.toFixed(3)

                          : "N/A"

                        }

                      </small>

                    </div>

                  )
                )}

              </div>

            )}

          </div>

        </section>

      </main>

    </div>
  );
}

export default App;