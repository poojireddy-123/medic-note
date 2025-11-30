import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Download, FileText, TrendingUp, CheckCircle2 } from "lucide-react";
import { toast } from "sonner";

interface ResultsSectionProps {
  results: {
    prediction: string;
    heatmap: string;
    report_pdf: string;
  };
}

const ResultsSection = ({ results }: ResultsSectionProps) => {
  const handleDownloadReport = () => {
    try {
      const link = document.createElement("a");
      link.href = `data:application/pdf;base64,${results.report_pdf}`;
      link.download = `medical-report-${Date.now()}.pdf`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      toast.success("Report downloaded successfully");
    } catch (error) {
      toast.error("Failed to download report");
      console.error("Download error:", error);
    }
  };

  return (
    <section className="py-8 md:py-12 px-4 md:px-6 bg-gradient-mesh">
      <div className="container mx-auto max-w-4xl">
        <div className="text-center mb-6 md:mb-8 animate-fade-in">
          <div className="inline-flex items-center gap-2 bg-primary/10 rounded-full px-3 py-1.5 mb-3 animate-scale-in">
            <CheckCircle2 className="h-4 w-4 text-primary animate-bounce-slow" />
            <span className="text-xs font-medium text-primary">Analysis Complete</span>
          </div>
          <h2 className="text-2xl md:text-3xl font-bold text-foreground">
            AI Prediction Results
          </h2>
        </div>

        <div className="grid gap-4 md:gap-6">
          {/* Prediction Card - Compact */}
          <Card className="bg-card shadow-card-medical border-border/50 overflow-hidden animate-slide-up hover:shadow-glow transition-all duration-300 hover:scale-[1.02]">
            <div className="flex items-center gap-3 bg-gradient-to-r from-primary/10 to-accent/10 p-4 border-b border-border/50">
              <div className="rounded-lg bg-primary/10 p-2 animate-scale-in">
                <FileText className="h-4 w-4 text-primary" />
              </div>
              <h3 className="text-lg font-bold text-foreground animate-fade-in delay-100">Diagnosis</h3>
            </div>
            <div className="p-4 md:p-6 animate-fade-in delay-200">
              <p className="text-xl md:text-2xl font-bold text-foreground">{results.prediction}</p>
            </div>
          </Card>

          {/* Heatmap and Download in 2-column layout on desktop */}
          <div className="grid md:grid-cols-2 gap-4 md:gap-6">
            {/* Heatmap Card - Compact */}
            <Card className="bg-card shadow-card-medical border-border/50 overflow-hidden animate-slide-up delay-100 hover:shadow-glow transition-all duration-300 hover:scale-[1.02] group">
              <div className="flex items-center gap-3 bg-gradient-to-r from-primary/10 to-accent/10 p-4 border-b border-border/50">
                <div className="rounded-lg bg-primary/10 p-2 group-hover:scale-110 transition-transform duration-300">
                  <TrendingUp className="h-4 w-4 text-primary" />
                </div>
                <h3 className="text-lg font-bold text-foreground">Heatmap</h3>
              </div>
              <div className="p-4">
                <p className="text-sm text-muted-foreground mb-3">
                  Highlighted suspicious regions
                </p>
                <div className="rounded-lg overflow-hidden border border-border shadow-sm group-hover:shadow-md transition-shadow duration-300">
                  <img
                    src={`data:image/png;base64,${results.heatmap}`}
                    alt="Medical scan heatmap"
                    className="w-full h-auto transform group-hover:scale-105 transition-transform duration-500"
                  />
                </div>
              </div>
            </Card>

            {/* Download Card - Compact */}
            <Card className="bg-card shadow-card-medical border-border/50 overflow-hidden animate-slide-up delay-200 hover:shadow-glow transition-all duration-300 hover:scale-[1.02]">
              <div className="flex items-center gap-3 bg-gradient-to-r from-primary/10 to-accent/10 p-4 border-b border-border/50">
                <div className="rounded-lg bg-primary/10 p-2 animate-scale-in delay-300">
                  <Download className="h-4 w-4 text-primary" />
                </div>
                <h3 className="text-lg font-bold text-foreground animate-fade-in delay-300">Report</h3>
              </div>
              <div className="p-4 md:p-6 flex flex-col justify-center h-full animate-fade-in delay-400">
                <p className="text-sm text-muted-foreground mb-4">
                  Download detailed diagnosis report for records and consultation
                </p>
                <Button
                  onClick={handleDownloadReport}
                  size="lg"
                  className="w-full bg-accent hover:bg-accent/90 text-accent-foreground shadow-medical transition-all duration-300 hover:shadow-glow hover:scale-105 group"
                >
                  <Download className="mr-2 h-5 w-5 group-hover:animate-bounce-slow" />
                  Download PDF
                </Button>
              </div>
            </Card>
          </div>
        </div>
      </div>
    </section>
  );
};

export default ResultsSection;
