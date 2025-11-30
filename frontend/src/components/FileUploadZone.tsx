import { useRef, useState } from "react";
import { Upload, FileImage, X, CheckCircle2 } from "lucide-react";
import { Button } from "@/components/ui/button";

interface FileUploadZoneProps {
  onFileSelect: (file: File) => void;
  selectedFile: File | null;
}

const FileUploadZone = ({ onFileSelect, selectedFile }: FileUploadZoneProps) => {
  const fileInputRef = useRef<HTMLInputElement>(null);
  const [isDragging, setIsDragging] = useState(false);

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setIsDragging(true);
  };

  const handleDragLeave = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setIsDragging(false);
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setIsDragging(false);
    
    const files = e.dataTransfer.files;
    if (files && files[0]) {
      onFileSelect(files[0]);
    }
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;
    if (files && files[0]) {
      onFileSelect(files[0]);
    }
  };

  const handleClearFile = (e: React.MouseEvent) => {
    e.stopPropagation();
    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
    onFileSelect(null as any);
  };

  return (
    <div className="space-y-3">
      <div
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        className={`relative border-2 border-dashed rounded-xl p-6 md:p-8 text-center cursor-pointer transition-all duration-300 ${
          selectedFile 
            ? 'border-primary bg-primary/5 animate-scale-in' 
            : isDragging
            ? 'border-primary bg-primary/10 scale-105'
            : 'border-border hover:border-primary bg-muted/20 hover:bg-muted/40 hover:scale-[1.02]'
        }`}
        onClick={() => fileInputRef.current?.click()}
      >
        <input
          ref={fileInputRef}
          type="file"
          accept="image/jpeg,image/jpg,image/png"
          onChange={handleFileChange}
          className="hidden"
        />
        
        {!selectedFile ? (
          <div className="space-y-3">
            <div className="flex justify-center">
              <div className={`rounded-full bg-secondary p-3 md:p-4 transition-all duration-300 ${
                isDragging ? 'scale-110 animate-bounce-slow' : 'hover:scale-110'
              }`}>
                <Upload className="h-6 w-6 md:h-8 md:w-8 text-secondary-foreground" />
              </div>
            </div>
            <div className="animate-fade-in">
              <p className="text-base md:text-lg font-semibold text-foreground mb-1">
                {isDragging ? 'Drop it here!' : 'Drop your scan here'}
              </p>
              <p className="text-xs md:text-sm text-muted-foreground">
                or click to browse
              </p>
            </div>
          </div>
        ) : (
          <div className="space-y-3">
            <div className="flex justify-center">
              <div className="rounded-full bg-primary/10 p-3 md:p-4 relative animate-scale-in">
                <FileImage className="h-6 w-6 md:h-8 md:w-8 text-primary" />
                <CheckCircle2 className="h-4 w-4 text-primary absolute -top-1 -right-1 bg-background rounded-full animate-bounce-slow" />
              </div>
            </div>
            <div className="animate-fade-in">
              <p className="text-base md:text-lg font-semibold text-foreground mb-1 break-all px-2">
                {selectedFile.name}
              </p>
              <p className="text-xs md:text-sm text-muted-foreground">
                {(selectedFile.size / 1024 / 1024).toFixed(2)} MB
              </p>
            </div>
            <Button
              variant="outline"
              size="sm"
              onClick={handleClearFile}
              className="border-destructive/50 text-destructive hover:bg-destructive hover:text-destructive-foreground mt-2 transition-all duration-300 hover:scale-105"
            >
              <X className="h-4 w-4 mr-2" />
              Remove
            </Button>
          </div>
        )}
      </div>
    </div>
  );
};

export default FileUploadZone;
