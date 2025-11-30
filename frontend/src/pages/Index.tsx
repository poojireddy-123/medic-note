import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { toast } from "sonner";
import { Upload, FileImage, Brain, Activity, Sparkles } from "lucide-react";
import FileUploadZone from "@/components/FileUploadZone";
import ResultsSection from "@/components/ResultsSection";

const Index = () => {
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [results, setResults] = useState<{
    prediction: string;
    heatmap: string;
    report_pdf: string;
  } | null>(null);

  const handleFileSelect = (file: File | null) => {
    if (file) {
      if (file.size > 10 * 1024 * 1024) {
        toast.error("File size exceeds 10MB limit");
        return;
      }

      const validTypes = ["image/jpeg", "image/jpg", "image/png"];
      if (!validTypes.includes(file.type)) {
        toast.error("Please upload a JPG, JPEG, or PNG file");
        return;
      }

      setSelectedFile(file);
      setResults(null);
      toast.success("File uploaded successfully");
    } else {
      setSelectedFile(null);
      setResults(null);
    }
  };

  const handleAnalyze = async () => {
    if (!selectedFile) {
      toast.error("Please upload a medical scan first");
      return;
    }

    setIsAnalyzing(true);

    const formData = new FormData();
    formData.append("file", selectedFile);

    try {
      const response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        body: formData,
      });

      if (!response.ok) throw new Error("Analysis failed");

      const data = await response.json();
      setResults(data);
      toast.success("Analysis complete!");
    } catch (error) {
      toast.error("Failed to analyze image. Ensure backend is running.");
      console.error(error);
    } finally {
      setIsAnalyzing(false);
    }
  };

  return (
    <div className="min-h-screen bg-background">
      <header className="relative overflow-hidden bg-gradient-hero animate-gradient py-12 md:py-16 px-4 md:px-6">
        <div className="absolute inset-0 bg-gradient-mesh opacity-60" />
        <div className="absolute inset-0 bg-[radial-gradient(circle_at_50%_50%,rgba(255,255,255,0.1),transparent_70%)] animate-pulse-slow" />

        <div className="container mx-auto max-w-6xl relative z-10 text-center">
          <div className="inline-flex items-center gap-2 bg-white/10 backdrop-blur-sm rounded-full px-3 py-1.5 mb-4 border border-white/20 animate-fade-in">
            <Sparkles className="h-3.5 w-3.5 text-white animate-pulse-glow" />
            <span className="text-xs font-medium text-white">AI-Powered Analysis</span>
          </div>

          <h1 className="text-3xl md:text-5xl lg:text-6xl font-bold text-white mb-4 leading-tight">
            Medical AI Disease Prediction
          </h1>

          <p className="text-base md:text-lg text-white/90 mb-6 max-w-2xl mx-auto">
            Instant analysis of X-ray, CT, and MRI scans with AI-powered disease prediction
          </p>
        </div>
      </header>

      <section className="py-8 md:py-12 px-4 md:px-6">
        <div className="container mx-auto max-w-4xl">
          <Card className="bg-card shadow-card-medical border-border/50 overflow-hidden">
            <div className="p-4 md:p-6">
              <FileUploadZone onFileSelect={handleFileSelect} selectedFile={selectedFile} />

              <div className="mt-6 flex flex-col sm:flex-row items-center justify-center gap-3">
                <Button
                  onClick={handleAnalyze}
                  disabled={!selectedFile || isAnalyzing}
                  size="lg"
                  className="w-full sm:w-auto"
                >
                  {isAnalyzing ? (
                    <>
                      <Activity className="mr-2 h-5 w-5 animate-spin" />
                      Analyzing...
                    </>
                  ) : (
                    <>
                      <Brain className="mr-2 h-5 w-5" />
                      Analyze Image
                    </>
                  )}
                </Button>
              </div>
            </div>
          </Card>
        </div>
      </section>

      {results && <ResultsSection results={results} />}

      <footer className="bg-gradient-to-r from-card to-muted border-t border-border py-6 mt-12 text-center">
        <p className="text-sm text-muted-foreground">
          Medical AI © 2025 • Built by <span className="text-primary font-semibold">G. Yoganandha Reddy</span> 🚀
        </p>
      </footer>
    </div>
  );
};

export default Index;
